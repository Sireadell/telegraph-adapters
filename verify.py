"""Check each scorer page against the live Telegraph node. Python 3 standard library only, no key.

    python verify.py                 # every seat in scorers/
    python verify.py --id 1112       # one seat
    python verify.py --download      # also fetch each registered file and check its keccak256

Each line starts with "ok" when the node still says what the page says, or "changed" when it does not.
The board is live, so a seat can be lost later; "changed" then tells you what the node says today.
"""
import json
import sys
import urllib.request
from pathlib import Path

NODE = "https://devnode.telegraphprotocol.com/api/wasm"
HERE = Path(__file__).resolve().parent


def keccak256(data):
    """Plain keccak256 (the hash the registry stores), written out so no package is needed."""
    rot = [0, 1, 62, 28, 27, 36, 44, 6, 55, 20, 3, 10, 43, 25, 39, 41, 45, 15, 21, 8, 18, 2, 61, 56, 14]
    mask = (1 << 64) - 1
    rol = lambda v, n: ((v << n) | (v >> (64 - n))) & mask if n else v

    def permute(a):
        r = 1
        for _ in range(24):
            c = [a[x] ^ a[x + 5] ^ a[x + 10] ^ a[x + 15] ^ a[x + 20] for x in range(5)]
            d = [c[(x - 1) % 5] ^ rol(c[(x + 1) % 5], 1) for x in range(5)]
            a = [a[i] ^ d[i % 5] for i in range(25)]
            b = [0] * 25
            for x in range(5):
                for y in range(5):
                    b[y + 5 * ((2 * x + 3 * y) % 5)] = rol(a[x + 5 * y], rot[x + 5 * y])
            a = [b[i] ^ (~b[(i % 5 + 1) % 5 + 5 * (i // 5)] & b[(i % 5 + 2) % 5 + 5 * (i // 5)]) for i in range(25)]
            for j in range(7):
                r = ((r << 1) ^ ((r >> 7) * 0x71)) % 256
                if r & 2:
                    a[0] ^= 1 << ((1 << j) - 1)
        return a

    rate = 136
    data = bytearray(data) + b"\x01" + b"\x00" * ((-len(data) - 1) % rate)
    data[-1] |= 0x80
    state = [0] * 25
    for off in range(0, len(data), rate):
        block = data[off:off + rate]
        for i in range(rate // 8):
            state[i] ^= int.from_bytes(block[8 * i:8 * i + 8], "little")
        state = permute(state)
    return "".join(state[i].to_bytes(8, "little").hex() for i in range(4))


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "telegraph-adapters-verify"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main():
    args = sys.argv[1:]
    only = args[args.index("--id") + 1] if "--id" in args else None
    download = "--download" in args
    assert keccak256(b"") == "c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470"
    for path in sorted(HERE.glob("scorers/*/node-record.json")):
        saved = json.loads(path.read_text(encoding="utf-8"))["wasm"]
        rid = str(saved["registration_id"])
        if only and rid != only:
            continue
        live = json.loads(get(f"{NODE}/{rid}"))["wasm"]
        same = all(live[k] == saved[k] for k in ("intent_id", "wasm_url", "wasm_hash", "stage", "is_champion"))
        word = "ok" if same else "changed"
        print(f"{word} {rid} {live['intent_id']}: stage {live['stage']}, champion {live['is_champion']}")
        ev = live.get("eval") or {}
        print("   node says: " + (ev.get("reason") or f"gate {ev.get('gate')}, {ev.get('cases')} cases, {ev.get('mismatches')} mismatches"))
        if download:
            digest = "0x" + keccak256(get(live["wasm_url"]))
            word = "ok" if digest == "0x" + live["wasm_hash"].removeprefix("0x") else "changed"
            print(f"{word} {rid} file keccak256 {digest}")


if __name__ == "__main__":
    main()
