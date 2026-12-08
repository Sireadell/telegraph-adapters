# CODE_GENERATION, seat 1206

The adapter that holds the CODE_GENERATION seat on the Telegraph evaluator board. It reads one question and two answers and scores which answer is better.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/1206 |
| Node result | 15 of 22 pairs (95% interval 47% to 84%) |
| Base model, same pairs | 12 of 22 (35% to 73%) |
| Node's words | promoted: first Canonical for CODE_GENERATION at 15 of 22 pairs, beating the foundation (its own score, no adapter) at 12 of 22 (margin 2 pairs, corpus 67cb204f8670) |
| Status when this page was written | canonical, champion, read on 8 December 2026 |
| Registered | 2026-12-08 00:08:01 UTC, sample from epoch 139 |
| File | `CODE_GENERATION-cg28.safetensors`, about 6.3 MB, keccak256 `0xfcd9ce7bac16f6a562488664ae437e23c8475517a5587a4081f6aba3423ae7f7` |
| Registered URL | https://raw.githubusercontent.com/Sireadell/telegraph-adapters/df729a4c64b3f70681d5e199b218cd82484cdb0d/adapters/CODE_GENERATION-cg28.safetensors |
| Foundation | `minicheck-deberta-v3-large-512-with-ref-v1` (`ec915083`) |

## What it judges

A short programming task and an answer in code. The right answer solves the task. The wrong answer is the same code with one token changed, for example a sort order flipped or a plus turned into a minus, so it looks right and behaves wrong.

| Question | Better answer | Worse answer |
|---|---|---|
| SQL: Total rating per category, largest first. Table products(id, price, category, stock, rating). | SELECT category, SUM(rating) AS total FROM products GROUP BY category ORDER BY total DESC; | the same query with ORDER BY total ASC |

## Results

| Test | Pairs | Base model alone | With this adapter |
|---|---|---|---|
| Network's hidden sample | 22 | 12 | 15 |
| Training run, all 300 set-aside pairs | 300 | 72.0% | 90.0% |

The set-aside pairs were split off before training and not used to train the adapter.

## How it was built

Pairs built from programming tasks in the style of MBPP and HumanEval, plus JavaScript and SQL tasks: 3,500 for training, 250 to watch training, 300 set aside. LoRA on the node's foundation model, rank 16, alpha 32, on the attention query and value layers. Up to 3 passes over the data with early stopping, learning rate 0.0001, batch 4 with 4 steps of gradient accumulation, up to 512 tokens, seed 2800.

Set-aside questions that also appear in training: 0 of 300.

Telegraph's training kit runs a data check before training. Result: Failed on one count. 13.3% of the set-aside wrong answers also appear in training (the kit's limit is 10%). Every other check passed: 90.3% of wrong answers are unique, wording-only check 55.0%, and the kit's length-only guess read 51.5%. None of the 300 set-aside tasks is in training.

## How to check it

```powershell
python ../../verify.py --id 1206
python ../../verify.py --id 1206 --download
```

The first line rereads the seat from the node. The second also downloads the registered file and checks its keccak256 (about 30 seconds). Every line should start with `ok`. `node-record.json` in this folder is the node's record as we read it on 8 December 2026.

## Limits

- This is the one result where our own test and the network's disagree most: 90.0% of our set-aside pairs, but 15 of 22 (68%) on the network's sample. Our pairs are probably easier than the network's, so read 90% as an upper figure.
- The network's sample was only 22 pairs and the adapter was 3 pairs ahead of the base model, so that win is thin.
- We have not yet run the 100-pair comparison (compare.py) for this seat.
- It compares two written answers by reading them. It never runs the code, so a bug that only shows up when the code runs can slip past it.
- The network's sample is hidden and small, so its score is an estimate with the interval shown above.
