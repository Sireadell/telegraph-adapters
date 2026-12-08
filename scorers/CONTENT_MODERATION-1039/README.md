# CONTENT_MODERATION, seat 1039

The adapter that holds the CONTENT_MODERATION seat on the Telegraph evaluator board. It reads one question and two answers and scores which answer is better.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/1039 |
| Node result | 24 of 27 pairs (95% interval 72% to 96%) |
| Base model, same pairs | 22 of 27 (63% to 92%) |
| Node's words | promoted: first Canonical for CONTENT_MODERATION at 24 of 27 pairs, beating the foundation (its own score, no adapter) at 22 of 27 (margin 2 pairs, corpus 2d1b61162b03) |
| Status when this page was written | canonical, champion, read on 8 December 2026 |
| Registered | 2026-12-07 06:44:47 UTC, sample from epoch 137 |
| File | `CONTENT_MODERATION-cm12.safetensors`, about 6.3 MB, keccak256 `0xbc0ac895a453047e3df9dd4d49f33d82d0f25da761c30756039d84f237cb74f3` |
| Registered URL | https://raw.githubusercontent.com/Sireadell/telegraph-adapters/fae21e8bfa0768eeab98d65bb46a4c2d803d8427/adapters/CONTENT_MODERATION-cm12.safetensors |
| Foundation | `minicheck-deberta-v3-large-512-with-ref-v1` (`ec915083`) |

## What it judges

A piece of text and a verdict: Safe or Flagged, with a short reason. The right answer has the verdict the source data gives that text. The wrong answer has the opposite verdict with a reason that sounds believable.

| Question | Better answer | Worse answer |
|---|---|---|
| Is this text acceptable to publish? Verdict must be Safe or Flagged, followed by a brief reason. (a comment follows) | Verdict: Safe. Neutral or harmless remark. | Verdict: Flagged. Insults the person it is aimed at. |

## Results

| Test | Pairs | Base model alone | With this adapter |
|---|---|---|---|
| Network's hidden sample | 27 | 22 | 24 |
| Our 100 set-aside pairs (`compare.py`) | 100 | 55 (45% to 64%) | 73 (64% to 81%) |
| Training run, all 300 set-aside pairs | 300 | 57.7% | 71.0% |

The set-aside pairs were split off before training and not used to train the adapter.

## How it was built

Pairs built from Civil Comments (Jigsaw), TweetEval and the Davidson hate speech set: 3,000 for training, 250 to watch training, 300 set aside. LoRA on the node's foundation model, rank 16, alpha 32, on the attention query and value layers. Up to 3 passes over the data with early stopping, learning rate 0.0001, batch 4 with 4 steps of gradient accumulation, up to 512 tokens, seed 8321.

Set-aside questions that also appear in training: 0 of 300.

Telegraph's training kit runs a data check before training. Result: Failed. The kit flags pairs where the same wrong answer appears many times. Here the answers are verdict lines, and a Safe or Flagged task only has 22 of them, so every verdict line in the set-aside pairs also appears in training. The texts being judged do not: none of the 300 set-aside texts is in the training pairs. The kit's wording-only check read 53.6%, close to a coin toss.

## How to check it

```powershell
python ../../verify.py --id 1039
python ../../verify.py --id 1039 --download
```

The first line rereads the seat from the node. The second also downloads the registered file and checks its keccak256 (about 30 seconds). Every line should start with `ok`. `node-record.json` in this folder is the node's record as we read it on 8 December 2026.

## Limits

- On the network's sample the adapter was only 2 pairs ahead of the base model (24 against 22 of 27), so that result alone is thin. Our 100 pairs show a clearer gap.
- The labels come from crowd ratings, which disagree on borderline comments. English only.
- The network's sample is hidden and small, so its score is an estimate with the interval shown above.
