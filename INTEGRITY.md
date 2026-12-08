# Integrity: did our training use the material we uploaded?

Telegraph draws part of its hidden test from evaluation material that builders upload. A builder who trains on their own uploaded rows could score well on a test that contains those same rows. This page shows how we checked that we did not.

## What we uploaded

Evaluation material for four intents: CROSS_CHAIN_STATE_VERIFY, CRYPTO_TRANSFER_VERIFY, ONCHAIN_METRIC_VERIFY and TOKEN_TOTAL_SUPPLY_VERIFY. The files we hold locally contain 554 rows in 9 files. The network accepted 128 of them.

## What we trained

Five adapters, for CONTENT_MODERATION, NEWS_HEADLINES, VENDOR_VERIFY, FACT_CHECK and CODE_GENERATION. None of those five intents is one we uploaded material for. The six number checkers have no training at all.

## The check

For each adapter we took every training question and looked for its first 80 characters in all 554 uploaded rows.

| Adapter | Training pairs | Questions found in our uploaded material |
|---|---|---|
| CONTENT_MODERATION (cm12) | 3,000 | 0 |
| NEWS_HEADLINES (nh13) | 3,000 | 0 |
| VENDOR_VERIFY (vv13) | 3,000 | 0 |
| FACT_CHECK (fc13) | 3,000 | 0 |
| CODE_GENERATION (cg28) | 3,500 | 0 |

## What this does not show

- It covers our own uploads only. It cannot show whether other builders' uploads, or the network's hidden pairs, resemble our training data. We used public sources, so some overlap with someone else's material is possible.
- It matches the start of each question. A question reworded after the first 80 characters would not be caught.
- The set-aside pairs that each adapter is tested on are separate from this check. Their overlap with training is on each seat's page.
