# WEATHER_CHECK, seat 150

A number checker that holds the WEATHER_CHECK seat on the Telegraph evaluator board. It is a small WebAssembly file that takes the right number and a miner's number and gives a score from 0 to 1.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/150 |
| What it checks | a temperature reading, in tenths of a degree |
| Scoring rule | exact match |
| Node gate result | 1120 cases, 0 mismatches, deterministic: true |
| Node score | 1 |
| Status when this page was written | canonical, champion, read on 8 December 2026 |
| Registered | 2026-11-19 20:17:36 UTC |
| File | `WEATHER_CHECK_TEMPERATURE_r15.wasm`, keccak256 `0x55d85f29edc0636bb4d107e8904243cf6478fb0a6f2da5cdd82b808c442c996b` |
| Registered URL | https://raw.githubusercontent.com/Sireadell/tg-scorer/2129a8c5e3a279da3bbc4ddcbc3a2cb54483beb2/modules/WEATHER_CHECK_TEMPERATURE_r15.wasm |
| Source and tests | https://github.com/Sireadell/tg-scorer |

## What the score means

A score of 1 on the network means this checker follows the network's scoring rule exactly, on every case tried. It does not mean the checker is easy to pass: only the right number gets full credit.

## Hard cases

Each row is a wrong answer put through the actual file, next to the Telegraph kit's own reference rule. Both gave the same score in every case. Score 1 is full credit.

| Exact | Off by 1 unit | 0.1% | 0.25% | 0.5% | 1% | 10% | Sign flipped, zero, huge |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1* | 1* | 0 | 0 | 0 | 0 |

The true value is a small whole number (214, meaning 21.4 degrees), so a 0.1% or 0.25% change rounds back to the same number and scores 1. One unit off scores 0.

The full table for all six checkers is in [proof/checker-proof](https://github.com/Sireadell/tg-scorer/tree/main/proof/checker-proof) of the tg-scorer repository.

## How to check it

```powershell
python ../../verify.py --id 150
python ../../verify.py --id 150 --download
```

The first line rereads the seat from the node. The second also downloads the registered file and checks its keccak256. Every line should start with `ok`. `node-record.json` in this folder is the node's record as we read it on 8 December 2026.

## Limits

- This proves the checker follows the network's scoring rule. It does not compare it with other builders' checkers.
- A checker scores a number against a reference number. It does not fetch live data, so a live answer such as a price still depends on when the reference value was taken.
- The training-data and base-model comparison used for our adapter seats does not apply here, because a checker has no training.
