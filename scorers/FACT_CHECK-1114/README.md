# FACT_CHECK, seat 1114

The adapter that holds the FACT_CHECK seat on the Telegraph evaluator board. It reads one question and two answers and scores which answer is better.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/1114 |
| Node result | 26 of 30 pairs (95% interval 70% to 95%) |
| Base model, same pairs | 23 of 30 (59% to 88%) |
| Node's words | promoted: first Canonical for FACT_CHECK at 26 of 30 pairs, beating the foundation (its own score, no adapter) at 23 of 30 (margin 2 pairs, corpus 7f02a65c7c0a) |
| Status when this page was written | canonical, champion, read on 8 December 2026 |
| Registered | 2026-12-07 16:46:27 UTC, sample from epoch 138 |
| File | `FACT_CHECK-fc13.safetensors`, about 6.3 MB, keccak256 `0xb095d4a69c17bb26d0db8028bfc5aea5000169c8706241cd5636d377116c3ffe` |
| Registered URL | https://raw.githubusercontent.com/Sireadell/telegraph-adapters/7d94e5c49222ca41c4af0be4e9cf499db2c42e0a/adapters/FACT_CHECK-fc13.safetensors |
| Foundation | `minicheck-deberta-v3-large-512-with-ref-v1` (`ec915083`) |

## What it judges

A claim, sometimes with a line of evidence, and a verdict such as True, Mixed or False. The right answer has the verdict the source data gives. The wrong answer has a different verdict.

| Question | Better answer | Worse answer |
|---|---|---|
| Claim: Venom is usually connected to Spiderman. Evidence: Venom's first known host was Spider-Man. | True | False |

## Results

| Test | Pairs | Base model alone | With this adapter |
|---|---|---|---|
| Network's hidden sample | 30 | 23 | 26 |
| Our 100 set-aside pairs (`compare.py`) | 100 | 57 (47% to 66%) | 58 (48% to 67%) |
| Training run, all 300 set-aside pairs | 300 | 55.3% | 58.7% |

The set-aside pairs were split off before training and not used to train the adapter.

## How it was built

Pairs built from LIAR2, MultiFC, FEVER and VitaminC: 3,000 for training, 250 to watch training, 300 set aside. LoRA on the node's foundation model, rank 16, alpha 32, on the attention query and value layers. Up to 3 passes over the data with early stopping, learning rate 0.0001, batch 4 with 4 steps of gradient accumulation, up to 512 tokens, seed 8431.

Set-aside questions that also appear in training: 0 of 300.

Telegraph's training kit runs a data check before training. Result: Failed, for the same reason as content moderation: verdicts are short labels, so the same wrong labels repeat ("False" is the wrong answer in 8% of pairs). None of the 300 set-aside claims is in training. Wording-only check 51.6%. The kit also has a quality bar of 65% on the set-aside pairs, and this adapter reached 58.7%, so it missed that bar. We registered it anyway, and it won on the network's sample.

## How to check it

```powershell
python ../../verify.py --id 1114
python ../../verify.py --id 1114 --download
```

The first line rereads the seat from the node. The second also downloads the registered file and checks its keccak256 (about 30 seconds). Every line should start with `ok`. `node-record.json` in this folder is the node's record as we read it on 8 December 2026.

## Limits

- On our 100 pairs it is barely better than the base model (58 against 57). The network's win, 26 against 23 of 30, is a 3-pair lead that could be luck. The network's pairs also look easier: the base model alone gets 77% of them right, against 57% of ours.
- Our honest reading: it helps a little on easy claims and hardly at all on hard ones. A stronger fact check adapter is still to be built.
- The network's sample is hidden and small, so its score is an estimate with the interval shown above.
