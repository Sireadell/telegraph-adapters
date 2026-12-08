# FX_NOW, seat 148

A number checker that holds the FX_NOW seat on the Telegraph evaluator board. It is a small WebAssembly file that takes the right number and a miner's number and gives a score from 0 to 1.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/148 |
| What it checks | the current exchange rate for a currency pair |
| Scoring rule | relative tolerance of 0.5% set by the network, with credit that falls in a straight line to 0 at 1% |
| Node gate result | 1262 cases, 0 mismatches, deterministic: true |
| Node score | 1 |
| Status when this page was written | canonical, champion, read on 8 December 2026 |
| Registered | 2026-11-19 20:17:36 UTC |
| File | `FX_NOW_CAD_r15.wasm`, keccak256 `0x0f5fb3b1647aa434d3900487c4cc8af1a5153a43a053e6dc4e8ecc869d65eef8` |
| Registered URL | https://raw.githubusercontent.com/Sireadell/tg-scorer/2129a8c5e3a279da3bbc4ddcbc3a2cb54483beb2/modules/FX_NOW_CAD_r15.wasm |
| Source and tests | https://github.com/Sireadell/tg-scorer |

## What the score means

A score of 1 on the network means this checker follows the network's scoring rule exactly, on every case tried. It does not mean the checker is easy to pass: only the right number gets full credit.

## Hard cases

Each row is a wrong answer put through the actual file, next to the Telegraph kit's own reference rule. Both gave the same score in every case. Score 1 is full credit.

| Exact | Off by 1 unit | 0.1% | 0.25% | 0.5% | 1% | 10% | Sign flipped, zero, huge |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0.91 | 0.75 | 0.50 | 0 | 0 | 0 |

This is the one checker that gives partial credit, because the network sets a 0.5% tolerance for it. Off by 0.1% scores 0.91, 0.25% scores 0.75, 0.5% scores 0.50, and 1% or more scores 0.

The full table for all six checkers is in [proof/checker-proof](https://github.com/Sireadell/tg-scorer/tree/main/proof/checker-proof) of the tg-scorer repository.

## How to check it

```powershell
python ../../verify.py --id 148
python ../../verify.py --id 148 --download
```

The first line rereads the seat from the node. The second also downloads the registered file and checks its keccak256. Every line should start with `ok`. `node-record.json` in this folder is the node's record as we read it on 8 December 2026.

## Limits

- This proves the checker follows the network's scoring rule. It does not compare it with other builders' checkers.
- A checker scores a number against a reference number. It does not fetch live data, so a live answer such as a price still depends on when the reference value was taken.
- The training-data and base-model comparison used for our adapter seats does not apply here, because a checker has no training.
