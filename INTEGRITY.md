# Integrity: did our training use the material we uploaded?

Telegraph draws part of its hidden test from evaluation material that builders upload. A builder who trains on their own uploaded rows could score well on a test that contains those same rows. This page shows what we checked and what we could not.

## What we uploaded

The node shows 9,885 rows under our wallet across 76 intents, uploaded between 2 and 22 November (details in [eval-material](eval-material/README.md)). We hold local copies of only 554 of them, in 9 files, for four intents: CROSS_CHAIN_STATE_VERIFY, CRYPTO_TRANSFER_VERIFY, ONCHAIN_METRIC_VERIFY and TOKEN_TOTAL_SUPPLY_VERIFY. The network accepted 128 of those 554.

An earlier version of this page said we had uploaded material for four intents only. That was wrong: it described the files we still hold, not everything under the wallet.

## What we trained

Five adapters, for CONTENT_MODERATION, NEWS_HEADLINES, VENDOR_VERIFY, FACT_CHECK and CODE_GENERATION. The six number checkers have no training at all.

By exact intent name, the node holds no rows under our wallet for any of the five trained intents. One related intent does have rows: VENDOR_VERIFY_GENERAL, 290 rows, all eligible. VENDOR_VERIFY is the intent our vendor adapter was trained for.

## The check we ran

For each adapter we took every training question and looked for its first 80 characters in the 554 rows we hold.

| Adapter | Training pairs | Questions found in the 554 rows we hold |
|---|---|---|
| CONTENT_MODERATION (cm12) | 3,000 | 0 |
| NEWS_HEADLINES (nh13) | 3,000 | 0 |
| VENDOR_VERIFY (vv13) | 3,000 | 0 |
| FACT_CHECK (fc13) | 3,000 | 0 |
| CODE_GENERATION (cg28) | 3,500 | 0 |

## What this does not show

- It covers 554 of the 9,885 rows. The other 9,331 rows are under our wallet but we do not hold copies, so we could not compare them with training. This includes the 290 VENDOR_VERIFY_GENERAL rows, which are the ones most worth checking.
- The node returns only hashes, states and dates for uploaded rows, so the rest cannot be checked from the node either.
- It matches the start of each question. A question reworded after the first 80 characters would not be caught.
- It cannot show whether other builders' uploads, or the network's hidden pairs, resemble our training data. We used public sources, so some overlap with someone else's material is possible.
- The set-aside pairs that each adapter is tested on are separate from this check. Their overlap with training is on each seat's page.
