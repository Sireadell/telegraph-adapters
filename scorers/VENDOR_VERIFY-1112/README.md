# VENDOR_VERIFY, seat 1112

The adapter that holds the VENDOR_VERIFY seat on the Telegraph evaluator board. It reads one question and two answers and scores which answer is better.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/1112 |
| Node result | 17 of 30 pairs (95% interval 39% to 73%) |
| Base model, same pairs | 15 of 30 (33% to 67%) |
| Node's words | promoted: first Canonical for VENDOR_VERIFY at 17 of 30 pairs, beating the foundation (its own score, no adapter) at 15 of 30 (margin 2 pairs, corpus 2642db6d3098) |
| Status when this page was written | canonical, champion, read on 8 December 2026 |
| Registered | 2026-12-07 16:33:39 UTC, sample from epoch 138 |
| File | `VENDOR_VERIFY-vv13.safetensors`, about 6.3 MB, keccak256 `0xac7242b7832e7014fad1faafdb6b83734faab050ccb4b8faaac0a0d985bf467d` |
| Registered URL | https://raw.githubusercontent.com/Sireadell/telegraph-adapters/422cd6764635c6514c447a7053b149c10792901d/adapters/VENDOR_VERIFY-vv13.safetensors |
| Foundation | `minicheck-deberta-v3-large-512-with-ref-v1` (`ec915083`) |

## What it judges

A due diligence question about a named company and an answer with its registration status, LEI number, jurisdiction and city. The wrong answer changes one detail: the status, the city or the LEI.

| Question | Better answer | Worse answer |
|---|---|---|
| Vendor onboarding check: KKR KAKADU CREDIT FUND L.P.. Is it a registered legal entity? Return the LEI, jurisdiction and city. | verdict registered, LEI 254900PZETQWD6URPT56, CA-ON, Toronto | verdict registration lapsed, same LEI, CA-ON, Toronto |

## Results

| Test | Pairs | Base model alone | With this adapter |
|---|---|---|---|
| Network's hidden sample | 30 | 15 | 17 |
| Our 100 set-aside pairs (`compare.py`) | 100 | 45 (36% to 55%) | 70 (60% to 78%) |
| Training run, all 300 set-aside pairs | 300 | 52.0% | 68.3% |

The set-aside pairs were split off before training and not used to train the adapter.

## How it was built

Pairs built from GLEIF company registry records (CC0): 3,000 for training, 250 to watch training, 300 set aside. LoRA on the node's foundation model, rank 16, alpha 32, on the attention query and value layers. Up to 3 passes over the data with early stopping, learning rate 0.0001, batch 4 with 4 steps of gradient accumulation, up to 512 tokens, seed 9413.

Set-aside questions that also appear in training: 0 of 300.

Telegraph's training kit runs a data check before training. Result: Passed. Wording-only check 57.2%. No set-aside wrong answer appears in training. (Our own wording check in the main README read 59% on the set-aside pairs.)

## How to check it

```powershell
python ../../verify.py --id 1112
python ../../verify.py --id 1112 --download
```

The first line rereads the seat from the node. The second also downloads the registered file and checks its keccak256 (about 30 seconds). Every line should start with `ok`. `node-record.json` in this folder is the node's record as we read it on 8 December 2026.

## Limits

- This is our weakest network result: 17 of 30, 2 pairs ahead of the base model, and its interval still reaches below 50%. Our 100 pairs (70 against 45) are the stronger evidence, and those pairs are published so you can rerun them.
- The adapter compares answers against each other. It does not look anything up in the registry, so it cannot catch a detail that is wrong in both answers.
- The network's sample is hidden and small, so its score is an estimate with the interval shown above.
