"""Score the network's base model alone and with one of our adapters on the same test pairs.

    python compare.py VENDOR_VERIFY [more intents]

Reads pairs/<INTENT>.jsonl (prompt, chosen, rejected). Downloads the base model from the
organiser's release and the adapter from this repository. A pair counts as right when the
better answer scores higher. Needs about 8 GB of memory and no key.
Packages: torch numpy onnx transformers sentencepiece
"""
import collections
import json
import re
import struct
import sys
import urllib.request
from pathlib import Path

import numpy as np
import onnx
import torch
from transformers import AutoConfig, DebertaV2ForSequenceClassification
from tokenizers import Tokenizer

RELEASE = "https://github.com/telegraphprotocol/telegraph-foundation/releases/download/minicheck-deberta-v3-large-512-with-ref-v1"
REPO = "https://raw.githubusercontent.com/Sireadell/telegraph-adapters/main/adapters"
ADAPTERS = {"CONTENT_MODERATION": "cm12", "NEWS_HEADLINES": "nh13", "VENDOR_VERIFY": "vv13", "FACT_CHECK": "fc13"}
HERE = Path(__file__).resolve().parent
F = HERE / "foundation"
TARGETS = {"attn.query": "attention.self.query_proj", "attn.key": "attention.self.key_proj",
           "attn.value": "attention.self.value_proj", "attn.out": "attention.output.dense"}


def fetch(url, path):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        print("downloading", path.name, flush=True)
        urllib.request.urlretrieve(url, str(path) + ".part")
        Path(str(path) + ".part").rename(path)


def tensors(path):
    b = path.read_bytes()
    n = struct.unpack("<Q", b[:8])[0]
    head = json.loads(b[8:8 + n])
    meta = head.pop("__metadata__", {})
    out = {k: torch.from_numpy(np.frombuffer(b[8 + n + v["data_offsets"][0]:8 + n + v["data_offsets"][1]], "<f4")
                               .reshape(v["shape"]).copy()) for k, v in head.items()}
    return out, meta


def base_state():
    """The released base model is ONNX only; read its weights back into PyTorch names."""
    g = onnx.load(str(F / "foundation.onnx"), load_external_data=False).graph
    inits = {i.name: i for i in g.initializer}
    users = collections.defaultdict(list)
    for node in g.node:
        for x in node.input:
            users[x].append(node)

    def read(i):
        kv = {e.key: e.value for e in i.external_data}
        a = np.memmap(F / kv["location"], "<f4", "r", int(kv.get("offset", 0)), tuple(i.dims))
        return torch.from_numpy(np.array(a))

    names = {}
    for node in g.node:
        for w in node.input:
            if not (w.startswith("onnx::MatMul") and w in inits):
                continue
            queue, seen, found = [(node.output[0], 0)], set(), None
            while queue and not found:
                out, depth = queue.pop(0)
                for c in users[out]:
                    bias = [x for x in c.input if x.startswith("m.") and x.endswith(".bias")]
                    if bias:
                        found = re.sub(r"(\.inner)?\.bias$", ".weight", bias[0])
                        break
                    if depth < 6 and c.output[0] not in seen:
                        seen.add(c.output[0])
                        queue.append((c.output[0], depth + 1))
            assert found, w
            names[w] = found
    sd = {}
    for name, i in inits.items():
        if name.startswith("m."):
            sd[name[2:].replace(".inner.", ".")] = read(i)
        else:
            sd[names[name][2:]] = read(i).t().contiguous()
    head, _ = tensors(F / "head.safetensors")
    w = head["head.weight"]
    sd["classifier.weight"] = w.t().contiguous() if w.shape[1] == 2 else w
    sd["classifier.bias"] = head["head.bias"]
    return sd


def apply(model, base, path):
    """Base weights plus the adapter: each layer gets (alpha / rank) * A.B, and its own scoring head."""
    model.load_state_dict(base, strict=True)
    t, meta = tensors(path)
    scale = float(meta["alpha"]) / int(meta["rank"])
    modules = dict(model.named_modules())
    with torch.no_grad():
        for key, a in t.items():
            if not (key.startswith("lora.") and key.endswith(".A")):
                continue
            parts = key.split(".")  # lora.<layer>.attn.<name>.A
            layer, target = parts[1], ".".join(parts[2:4])
            linear = modules[f"deberta.encoder.layer.{layer}.{TARGETS[target]}"]
            linear.weight += scale * (a @ t[key[:-1] + "B"]).t()
        model.classifier.weight.copy_(t["head.weight"].t())
        model.classifier.bias.copy_(t["head.bias"])


def accuracy(model, tok, rows, label):
    right = 0
    for n, r in enumerate(rows, 1):
        scores = []
        for answer in (r["chosen"], r["rejected"]):
            ids = torch.tensor([tok.encode(f"### Task:\n{r['prompt']}\n\n### Answer:\n{answer}").ids])
            with torch.no_grad():
                logits = model(input_ids=ids, attention_mask=torch.ones_like(ids)).logits[0]
            scores.append(float(logits[1] - logits[0]))
        right += scores[0] > scores[1]
        if n % 25 == 0:
            print(f"  {label} {n}/{len(rows)}: {right} right", flush=True)
    return right


def main():
    wanted = sys.argv[1:] or [i for i in ADAPTERS if (HERE / "pairs" / f"{i}.jsonl").exists()]
    for name in ("foundation.onnx", "foundation.onnx.data", "head.safetensors", "tokenizer.json"):
        fetch(f"{RELEASE}/{name}", F / name)
    tok = Tokenizer.from_file(str(F / "tokenizer.json"))
    tok.enable_truncation(512)
    base = base_state()
    config = AutoConfig.from_pretrained("lytang/MiniCheck-DeBERTa-v3-Large", num_labels=2)
    model = DebertaV2ForSequenceClassification(config).eval()
    for intent in wanted:
        rows = [json.loads(l) for l in open(HERE / "pairs" / f"{intent}.jsonl", encoding="utf-8")]
        adapter = HERE / "adapters" / f"{intent}-{ADAPTERS[intent]}.safetensors"
        fetch(f"{REPO}/{adapter.name}", adapter)
        model.load_state_dict(base, strict=True)
        alone = accuracy(model, tok, rows, f"{intent} base")
        apply(model, base, adapter)
        both = accuracy(model, tok, rows, f"{intent} adapter")
        print(f"RESULT {intent}: base alone {alone}/{len(rows)}, with adapter {both}/{len(rows)}", flush=True)


if __name__ == "__main__":
    main()
