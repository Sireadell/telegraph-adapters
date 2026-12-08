# About these test pairs

Each file holds 100 pairs that we set aside before training and never trained on. They are our own test data, not the network's hidden test. Each file is 100 pairs drawn at random (seed 1) from that topic's set-aside pairs, which is how `compare.py` is meant to be run.

| File | Built from | Terms as we found them |
|---|---|---|
| `VENDOR_VERIFY.jsonl` | GLEIF company registry records | CC0 |
| `NEWS_HEADLINES.jsonl` | HuffPost News Category dataset and AG News | HuffPost is listed as CC0 or CC BY 4.0 on mirrors. AG News has no stated licence, only a note that it is meant for non-commercial research |
| `FACT_CHECK.jsonl` | LIAR2, MultiFC, FEVER and VitaminC | FEVER and VitaminC are CC BY-SA 3.0 (Wikipedia text). We found no licence statement for LIAR2 or MultiFC |

We read these terms from dataset cards and mirrors, not from each dataset's original site, so check them before reusing the text. Please credit the original datasets. These files are short excerpts shared for non-commercial research and for checking our results.

The pairs do not record which source each row came from, so we could not publish only the rows with the clearest terms.

We have not published the content moderation pairs. Part of that set comes from tweets, and X's terms restrict republishing tweet text. The set also contains offensive language.

If you are a rights holder and want a row removed, open an issue.
