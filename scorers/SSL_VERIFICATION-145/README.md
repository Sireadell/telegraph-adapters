# SSL_VERIFICATION, seat 145

A number checker that holds the SSL_VERIFICATION seat on the Telegraph evaluator board. It is a small WebAssembly file that takes the right number and a miner's number and gives a score from 0 to 1.

| | |
|---|---|
| Node record | https://devnode.telegraphprotocol.com/api/wasm/145 |
| What it checks | whether a website's security certificate is valid, as a yes or no |
| Scoring rule | exact match |
| Node gate result | 1120 cases, 0 mismatches, deterministic: true |
| Node score | 1 |
| Status when this page was written | canonical, champion, read on 8 December 2026 |
| Registered | 2026-11-19 20:11:12 UTC |
| File | `SSL_VERIFICATION_CERT_r15.wasm`, keccak256 `0xa3ee866d2b2eec17ca7b2c6f75a58472353b26524dc104894112fcfd1e373563` |
| Registered URL | https://raw.githubusercontent.com/Sireadell/tg-scorer/2129a8c5e3a279da3bbc4ddcbc3a2cb54483beb2/modules/SSL_VERIFICATION_CERT_r15.wasm |
| Source and tests | https://github.com/Sireadell/tg-scorer |

## What the score means

A score of 1 on the network means this checker follows the network's scoring rule exactly, on every case tried. It does not mean the checker is easy to pass: only the right number gets full credit.

## Hard cases

Each row is a wrong answer put through the actual file, next to the Telegraph kit's own reference rule. Both gave the same score in every case. Score 1 is full credit.

| Exact | Off by 1 unit | 0.1% | 0.25% | 0.5% | 1% | 10% | Sign flipped, zero, huge |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1* | 1* | 1* | 1* | 1* | 0 |

The true answer is the whole number 1, so changes of 0.1% to 10% round back to 1 and are the same answer. A different number (such as 2), a flipped sign, zero or a huge value scores 0.

The full table for all six checkers is in [proof/checker-proof](https://github.com/Sireadell/tg-scorer/tree/main/proof/checker-proof) of the tg-scorer repository.

## How to check it

```powershell
python ../../verify.py --id 145
python ../../verify.py --id 145 --download
```

The first line rereads the seat from the node. The second also downloads the registered file and checks its keccak256. Every line should start with `ok`. `node-record.json` in this folder is the node's record as we read it on 8 December 2026.

## Limits

- This proves the checker follows the network's scoring rule. It does not compare it with other builders' checkers.
- A checker scores a number against a reference number. It does not fetch live data, so a live answer such as a price still depends on when the reference value was taken.
- The training-data and base-model comparison used for our adapter seats does not apply here, because a checker has no training.
