# CURRENCY_EXCHANGE, seat 147

A number checker that holds the CURRENCY_EXCHANGE seat on the Telegraph evaluator board. It is a small WebAssembly file that takes the right number and a miner's number and gives a score from 0 to 1.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/147 |
| What it checks | the result of converting an amount from one currency to another |
| Scoring rule | exact match |
| Node gate result | 1120 cases, 0 mismatches, deterministic: true |
| Node score | 1 |
| Status when this page was written | canonical, champion, read on 8 December 2026 |
| Registered | 2026-11-19 20:17:36 UTC |
| File | `CURRENCY_EXCHANGE_CONVERT_r15.wasm`, keccak256 `0xfff551eb4299d108d75c978c4c781867421ed0f4c0721412f216ff0d73e75734` |
| Registered URL | https://raw.githubusercontent.com/Sireadell/tg-scorer/2129a8c5e3a279da3bbc4ddcbc3a2cb54483beb2/modules/CURRENCY_EXCHANGE_CONVERT_r15.wasm |
| Source and tests | https://github.com/Sireadell/tg-scorer |

## What the score means

A score of 1 on the network means this checker follows the network's scoring rule exactly, on every case tried. It does not mean the checker is easy to pass: only the right number gets full credit.

## Hard cases

Each row is a wrong answer put through the actual file, next to the Telegraph kit's own reference rule. Both gave the same score in every case. Score 1 is full credit.

| Exact | Off by 1 unit | 0.1% | 0.25% | 0.5% | 1% | 10% | Sign flipped, zero, huge |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Only the right number scores. One unit off scores 0.

The full table for all six checkers is in [proof/checker-proof](https://github.com/Sireadell/tg-scorer/tree/main/proof/checker-proof) of the tg-scorer repository.

## How to check it

```powershell
python ../../verify.py --id 147
python ../../verify.py --id 147 --download
```

The first line rereads the seat from the node. The second also downloads the registered file and checks its keccak256. Every line should start with `ok`. `node-record.json` in this folder is the node's record as we read it on 8 December 2026.

## Limits

- This proves the checker follows the network's scoring rule. It does not compare it with other builders' checkers.
- A checker scores a number against a reference number. It does not fetch live data, so a live answer such as a price still depends on when the reference value was taken.
- The training-data and base-model comparison used for our adapter seats does not apply here, because a checker has no training.
