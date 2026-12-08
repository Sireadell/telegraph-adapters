# Eval material: rows our wallet uploaded to the Telegraph node

Eval material is a different thing from the adapters in this repo. An adapter is a file registered for a judging seat. Eval material is a set of question, right answer and wrong answer rows that a builder signs and uploads, and Telegraph uses uploaded rows to build its hidden tests.

## What the node says (read on 8 December 2026)

| | |
|---|---|
| Wallet | `0xb3fb14fecac09efbd0c74fc07d50d7ed1eef2b53` (the same wallet that holds the seats) |
| Rows held under the wallet | 9,885 |
| Eligible | 8,860 |
| Waiting under a limit (quarantine) | 622 |
| Rejected | 360 |
| Superseded | 43 |
| Intents with rows | 76 |
| Uploaded between | 2 November and 22 November 2026 |

`intents.csv` lists the rows and eligible rows for each intent, as the node reports them.

## Check it yourself

No key and no wallet needed. Python 3 standard library only:

```powershell
python verify_eval.py
```

It asks the node for every row under the wallet and prints the totals. They should match the table above, or be higher if more rows were added later.

## Limits

- The node returns only row hashes, states and dates. It does not show row text, so this page cannot show you the rows themselves.
- We have not mapped these 76 intents to the 15 missions ourselves, so this page does not claim a mission count.
- The rows were uploaded before 1 December.
- We hold local copies of only 554 of these rows. The leakage check in [INTEGRITY.md](../INTEGRITY.md) covers those 554, not the other 9,331.
