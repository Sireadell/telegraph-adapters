# History

What happened, in date order, for the Evaluator work in this repository. Times are UTC. Dates and counts come from this repository's commit log, the Telegraph node and the board snapshots in `evidence/`.

| Date | What happened |
|---|---|
| 18 Nov | Repository created. First adapters added, for nine Evaluator intents. |
| 19 Nov | Six number checkers registered, seats 145 to 150 (SSL_VERIFICATION, CRYPTO_PRICE, CURRENCY_EXCHANGE, FX_NOW, STOCK_PRICE, WEATHER_CHECK). All six still hold their seats. They live in [tg-scorer](https://github.com/Sireadell/tg-scorer). |
| 2 to 22 Nov | We uploaded evaluation rows to the node: 9,885 rows over 76 intents, as the node reports today. See [eval-material](eval-material/README.md). |
| 18 to 24 Nov | Adapters rebuilt and registered in batches. 24 Nov: the contents, hash check and set-aside results were written up in the README. |
| 1 to 3 Dec | 54 commits of new and rebuilt adapters. |
| 7 Dec | 112 commits, the most active day. Four adapter seats won: CONTENT_MODERATION 1039 (06:44), NEWS_HEADLINES 1100 (16:14), VENDOR_VERIFY 1112 (16:33), FACT_CHECK 1114 (16:46). |
| 8 Dec | CODE_GENERATION 1206 won (00:08). The same day we added a page per seat, `verify.py`, the 100-pair comparison and its results, the build guide, a mission list, a hash list and board snapshots. |
| 8 Dec | Correction: [INTEGRITY.md](INTEGRITY.md) had said we uploaded evaluation material for four intents only. The node shows 9,885 rows under our wallet. The page was rewritten and now says which rows we could and could not check against training. |
| 8 Dec | Published the news headlines and fact check test pairs, with [their source terms](pairs/NOTICE.md). The content moderation pairs are not published. |

## Where the entries stand

Our entries on the board on 8 December, by stage ([evidence/our-entries-2026-12-08.json](evidence/our-entries-2026-12-08.json)):

| Stage | Entries |
|---|---|
| Canonical (a seat) | 11 |
| Waiting for the network to bring a new test round | 102 |
| Registered, eligible | 11 |
| Rejected | 172 |
| Replaced by a better entry | 29 |
| Deactivated | 3 |
| Total | 317 |

Most adapters in this repository do not hold a seat today. Only the five adapters named on the README do. The rest were rejected, replaced, or are still waiting.

## What did not work

- 172 of our 317 entries were rejected by the network, and 29 more were replaced by better ones. The 11 seats we hold are the survivors.
- The training kit's own data check failed for content moderation, fact check and code generation, and we registered them anyway. Each scorer page says so.
- Our fact check adapter won the network's sample (26 against 23 of 30) but barely moves on our own 100 pairs (58 against 57).
- The links that serve our adapters run through a temporary tunnel on one PC, not a permanent host.
