# NEWS_HEADLINES, seat 1100

The adapter that holds the NEWS_HEADLINES seat on the Telegraph evaluator board. It reads one question and two answers and scores which answer is better.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/1100 |
| Node result | 21 of 25 pairs (95% interval 65% to 94%) |
| Base model, same pairs | 15 of 25 (41% to 77%) |
| Node's words | promoted: first Canonical for NEWS_HEADLINES at 21 of 25 pairs, beating the foundation (its own score, no adapter) at 15 of 25 (margin 2 pairs, corpus 55606b6355d8) |
| Status when this page was written | canonical, champion, read on 8 December 2026 |
| Registered | 2026-12-07 16:14:27 UTC, sample from epoch 138 |
| File | `NEWS_HEADLINES-nh13.safetensors`, about 6.3 MB, keccak256 `0x508ee9b93ef71dcf5f8bec77df77f75c28bde5746d0b3e293767f91cfcc977ec` |
| Registered URL | https://raw.githubusercontent.com/Sireadell/telegraph-adapters/9511d5e8e0dc7b32a52e2b5a2f36749487cfd1cd/adapters/NEWS_HEADLINES-nh13.safetensors |
| Foundation | `minicheck-deberta-v3-large-512-with-ref-v1` (`ec915083`) |

## What it judges

A request for headlines on a topic or a place, and an answer that gives a headline. The right answer is a real headline that fits the request. The wrong answer is a real headline that does not fit, often one about the same person or a nearby topic.

| Question | Better answer | Worse answer |
|---|---|---|
| Fetch news headlines for: Canada | Ryan Gosling Urges End To Gestation Crates For Pigs | Ryan Gosling Reveals To GQ Australia He Loves To Knit |

## Results

| Test | Pairs | Base model alone | With this adapter |
|---|---|---|---|
| Network's hidden sample | 25 | 15 | 21 |
| Our 100 set-aside pairs (`compare.py`) | 100 | 53 (43% to 62%) | 92 (85% to 96%) |
| Training run, all 300 set-aside pairs | 300 | 53.3% | 93.0% |

The set-aside pairs were split off before training and not used to train the adapter.

## How it was built

Pairs built from News Category (HuffPost) and AG News: 3,000 for training, 250 to watch training, 300 set aside. LoRA on the node's foundation model, rank 16, alpha 32, on the attention query and value layers. Up to 3 passes over the data with early stopping, learning rate 0.0001, batch 4 with 4 steps of gradient accumulation, up to 512 tokens, seed 8433.

Set-aside questions that also appear in training: 225 of 300 reuse a question's wording, such as "Fetch news headlines for: Canada". No right answer repeats.

Telegraph's training kit runs a data check before training. Result: Passed. Wording-only check 50.4%, a coin toss. 4.9% of set-aside wrong answers also appear in training.

## How to check it

```powershell
python ../../verify.py --id 1100
python ../../verify.py --id 1100 --download
```

The first line rereads the seat from the node. The second also downloads the registered file and checks its keccak256 (about 30 seconds). Every line should start with `ok`. `node-record.json` in this folder is the node's record as we read it on 8 December 2026.

## Limits

- Many requests share the same short wording, so the adapter learns what fits a topic, not what is new today. It cannot know which headline is the latest.
- Headlines come from two archives, mostly US and international English news.
- The network's sample is hidden and small, so its score is an estimate with the interval shown above.
