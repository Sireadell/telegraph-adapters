# Telegraph adapters

LoRA adapter packages for Telegraph Protocol Evaluator intents. Each file is a small `.safetensors` adapter that sits on top of one of the network's foundation models and compares two answers to the same prompt, picking the better one. The five champion adapters below use `minicheck-deberta-v3-large-512-with-ref-v1`. Some older files use `modernbert-base-lora16-v1`.

This repository holds the adapters we submitted as an Evaluator. The files are public so anyone can download one, check its hash against the registry, and run it.

## Where to find each judging point

| Judging point | Where it is shown |
|---|---|
| Validity and beating the baseline | [Champion seats](#champion-seats) (network's own test, adapter next to base model) and [Run the comparison yourself](#run-the-comparison-yourself) (100 set-aside pairs per intent) |
| Integrity | [How the five champion adapters were built](#how-the-five-champion-adapters-were-built): set-aside pairs and the wording-only cheating check. Each [scorer page](#champion-seats) also gives the training kit's data check, including the three that failed it, and its limits. [INTEGRITY.md](INTEGRITY.md) checks our training questions against the 554 uploaded rows we hold copies of, and says plainly that the other 9,331 uploaded rows are unchecked |
| Reproducibility | [Check a win yourself](#check-a-win-yourself): `verify.py` (no key, no installs) and `compare.py`. `manifest.json` lists every seat with its file hash, `SHA256SUMS` covers every document in this repository, and `evidence/` holds dated snapshots of the board |
| Coverage | [Champion seats](#champion-seats), [MISSIONS.md](MISSIONS.md) (which of the 15 missions name each seat), [eval-material](eval-material/README.md) (9,885 rows uploaded under our wallet, 76 intents, with `verify_eval.py`) and [Seats held earlier](#seats-held-earlier) |
| Documentation | [GUIDE.md](GUIDE.md) (how the adapters are made, and what went wrong), [HISTORY.md](HISTORY.md) (what happened, by date), one page per seat in `scorers/`, plus [How the five champion adapters were built](#how-the-five-champion-adapters-were-built) and [How the adapters were trained and tested](#how-the-adapters-were-trained-and-tested) |

## Champion seats

Eleven seats on the [public evaluator board](https://devnode.telegraphprotocol.com/api/wasm) as of 8 December 2026. Five are adapters from this repository. The other six are number checkers; their pages are in `scorers/` too. The figures are from the network's own test, next to the base model with no adapter. Each intent links to its own page: what it judges, every result, how it was built, how to check it and its limits.

| Intent | Seat | File | Adapter | Base model |
|---|---|---|---|---|
| [CONTENT_MODERATION](scorers/CONTENT_MODERATION-1039) | 1039 | `CONTENT_MODERATION-cm12` | 24 of 27 | 22 of 27 |
| [NEWS_HEADLINES](scorers/NEWS_HEADLINES-1100) | 1100 | `NEWS_HEADLINES-nh13` | 21 of 25 | 15 of 25 |
| [VENDOR_VERIFY](scorers/VENDOR_VERIFY-1112) | 1112 | `VENDOR_VERIFY-vv13` | 17 of 30 | 15 of 30 |
| [FACT_CHECK](scorers/FACT_CHECK-1114) | 1114 | `FACT_CHECK-fc13` | 26 of 30 | 23 of 30 |
| [CODE_GENERATION](scorers/CODE_GENERATION-1206) | 1206 | `CODE_GENERATION-cg28` | 15 of 22 | 12 of 22 |

The other six are number checkers that live in [tg-scorer](https://github.com/Sireadell/tg-scorer), each with its own page: [SSL_VERIFICATION](scorers/SSL_VERIFICATION-145) (145), [CRYPTO_PRICE](scorers/CRYPTO_PRICE-146) (146), [CURRENCY_EXCHANGE](scorers/CURRENCY_EXCHANGE-147) (147), [FX_NOW](scorers/FX_NOW-148) (148), [STOCK_PRICE](scorers/STOCK_PRICE-149) (149) and [WEATHER_CHECK](scorers/WEATHER_CHECK-150) (150). Each shows a score of 1.0 on the board. That score means it follows the network's scoring rule exactly: each page shows near-miss answers going through the real file, and only the right number gets full credit.

## Check a win yourself

Each of these scorers gets one question and two answers and picks the better answer. To see the network's own result for the five adapter seats, paste this into Windows PowerShell. You don't need a key or an account.

```powershell
$b = Invoke-RestMethod https://devnode.telegraphprotocol.com/api/wasm
foreach ($n in 'CONTENT_MODERATION','NEWS_HEADLINES','VENDOR_VERIFY','FACT_CHECK','CODE_GENERATION') { $c = $b.intents.$n.entries | Where-Object is_champion | Select-Object -First 1; "$($c.registration_id) $n $($c.eval.reason)" }
```

On 8 December 2026 it printed seats 1039, 1100, 1112, 1114 and 1206, each line giving the adapter's score and the base model's score on the same pairs. The board is live, so a seat can change hands later.

Or, with Python 3 and nothing else installed:

```powershell
python verify.py              # rereads every seat in scorers/ from the network
python verify.py --download   # also downloads each registered file and checks its keccak256
```

Every line should start with `ok`.

## Check a win in 2 minutes

You need Python 3 and nothing else. In Windows PowerShell, this checks seat 1112 (vendor verify) against the network and confirms the registered file is the one in this repository. Change the seat folder name to check another.

```powershell
mkdir check; cd check
mkdir scorers\VENDOR_VERIFY-1112
iwr https://raw.githubusercontent.com/Sireadell/telegraph-adapters/main/verify.py -OutFile verify.py
iwr https://raw.githubusercontent.com/Sireadell/telegraph-adapters/main/scorers/VENDOR_VERIFY-1112/node-record.json -OutFile scorers\VENDOR_VERIFY-1112\node-record.json
python verify.py --download
```

Every line should start with `ok`. If one says `changed`, the seat has changed hands since this page was written, and the line shows what the network says now.

## Run the comparison yourself

The network's test uses 25 to 30 pairs, which is a small sample. So we ran a bigger one: 100 pairs per intent, drawn at random from pairs we set aside before training. These are our own pairs, not the network's hidden test. `compare.py` scores each pair with the base model alone, then again with our adapter added, and counts how often the better answer gets the higher score.

| Intent | Base model alone | With our adapter |
|---|---|---|
| NEWS_HEADLINES | 53 of 100 | 92 of 100 |
| CONTENT_MODERATION | 55 of 100 | 73 of 100 |
| VENDOR_VERIFY | 45 of 100 | 70 of 100 |
| FACT_CHECK | 57 of 100 | 58 of 100 |

Fact check barely moved on our pairs. On the network's test it won 26 of 30 against 23 of 30, but a 3-pair lead on 30 pairs could be luck. Our pairs are also harder: the base model alone gets 57% of them right, against 77% of the network's. They come from LIAR2, MultiFC, FEVER and VitaminC, where both answers often sound believable. Our honest reading is that this adapter helps a little on easy fact-check questions and hardly at all on hard ones.

We have not yet run this 100-pair comparison for code generation, the newest seat. The 100 vendor verify pairs (`pairs/VENDOR_VERIFY.jsonl`, GLEIF, CC0), the 100 news headlines pairs and the 100 fact check pairs are in `pairs/`. The news and fact check sets come from datasets whose sharing terms are mixed, so [pairs/NOTICE.md](pairs/NOTICE.md) lists each source and its terms. We have not published the 100 content moderation pairs: part of that set comes from tweets, and the set contains offensive language. You can still run the script on your own pairs in the same format: one JSON object per line with `prompt`, `chosen` and `rejected`.

To rerun vendor verify, with Python installed:

```powershell
pip install torch numpy onnx transformers sentencepiece
python compare.py VENDOR_VERIFY
```

The news headlines and fact check sets run the same way: `python compare.py NEWS_HEADLINES FACT_CHECK`. With no name it runs every topic that has a pairs file. The last lines should read `RESULT NEWS_HEADLINES: base alone 53/100, with adapter 92/100` and `RESULT FACT_CHECK: base alone 57/100, with adapter 58/100`.

It downloads the base model from Telegraph's own release (about 1.7 GB) and the adapter from this repository, needs about 8 GB of memory and no key, and took about 5 minutes per intent on the small rented machine we used. The last line should read `RESULT VENDOR_VERIFY: base alone 45/100, with adapter 70/100`.

## How the five champion adapters were built

Each one learned from 3,000 pairs (3,500 for code generation), a right answer next to a wrong one, built from public data. 300 more were set aside before training. No source record appears in both piles, though some news headline questions are worded the same in both.

| Adapter | Public data used | Guessing from wording alone, on the set-aside pairs |
|---|---|---|
| NEWS_HEADLINES | News Category (HuffPost) and AG News | 51 to 53% |
| FACT_CHECK | LIAR2, MultiFC, FEVER and VitaminC | 48 to 49% |
| VENDOR_VERIFY | GLEIF company registry records (CC0) | 59% |
| CONTENT_MODERATION | Civil Comments (Jigsaw), TweetEval and Davidson hate speech | 53.6% (training kit's check) |
| CODE_GENERATION | Programming tasks in the style of MBPP and HumanEval, plus JavaScript and SQL tasks | 55.0% (training kit's check) |

The last column is a cheating check. A simple program that only counts words in the answer tries to spot the right one. A result near 50% is a coin toss, which means the wording of an answer alone gives little away. Vendor verify sits a little above that.

## Seats held earlier

These adapters also won their seat on the network's test and no longer hold it. The board keeps the record of each win.

| Intent | Seat | Result when it won |
|---|---|---|
| CUSTOMER_TICKET_RESOLUTION | 130 | 100% of 30 pairs, ahead of the previous holder at 96.67% |
| CUSTOMER_TICKET_RESOLUTION | 321 | 96.67% of 30 pairs |
| URL_SCAN | 353 | 96.30% of 27 pairs |
| PRODUCT_AUTHENTICITY | 167 | 90% of 30 pairs |
| PRODUCT_AUTHENTICITY | 351 | 90% of 30 pairs |
| SOCIAL_BOT_DETECTION | 801 | 87.50% of 24 pairs |
| SOCIAL_BOT_DETECTION | 873 | 16 of 24, base model 10 of 24 |
| CONTRACT_OBLIGATION_AUDIT | 349 | 86.21% of 29 pairs |
| LANGUAGE_TRANSLATION | 405 | 77.78% of 27 pairs, ahead of the previous holder at 70.37% |
| STORM_ALERT | 607 | 76.67% of 30 pairs, ahead of the previous holder at 63.33% |
| GRAMMAR_SPELL_CHECK | 787 | 75% of 16 pairs |

## What is here

| Item | Detail |
|---|---|
| `adapters/` | 262 adapter files across 92 intents |
| File name | `<INTENT>-<first 8 hex characters of the file hash>.safetensors`, or a short build name such as `VENDOR_VERIFY-vv13` |
| Intents covered | The intent is the first part of each file name |

Several intents have more than one file. Later files are retrains; the registry decides which one is live.

## Check a file against the registry

The hash the registry stores is the keccak256 of the file's bytes. To confirm that a downloaded file is the one a registry entry points to:

```js
// node check.mjs adapters/CODE_REVIEW-660d6f29.safetensors
import { readFileSync } from 'fs';
import { keccak256 } from 'ethers';
console.log(keccak256(readFileSync(process.argv[2])));
```

The first 8 hex characters after `0x` must match the number in the file name. Compare the full value with the `wasm_hash` of the entry at `https://devnode.telegraphprotocol.com/api/wasm`.

## How the adapters were trained and tested

Every adapter is trained on preference pairs: one prompt, one better answer, one worse answer. The two answers differ in one detail, so the adapter has to notice the detail instead of the style.

For CODE_REVIEW the pairs were built from public lint-rule documentation for Rust, Python and JavaScript, plus bug pairs made by changing one operator in a short function. The worse answer is one of:

- a review of the wrong finding for that code
- the right finding but the wrong category
- an approval of code that has a problem
- the right line number but a fix in the wrong direction
- the wrong line

The same prompts are written in several shapes (JSON, a list of findings, plain text, markdown, YAML-like text) and with the code laid out normally or squashed onto one line, so the adapter cannot lean on formatting.

Held-out results for the current CODE_REVIEW file (`CODE_REVIEW-660d6f29`), on pairs built only from material the adapter never trained on:

| Test set | Pairs | Correct |
|---|---|---|
| Hard set (one-detail differences, several shapes) | 128 | 118 (92%) |
| Out-of-distribution set (Rust bugs, answer shapes and prompt wording not seen in training) | 80 | 76 (95%) |

Weakest case: choosing the right lint category when the finding itself is right (3 of 10).

## Limits and lessons

- These are our own tests, built from public sources. They are not the network's hidden pairs, and a pass here does not guarantee a pass there.
- An earlier CODE_REVIEW build scored 60.71% on the network's 28 hidden pairs, under the 70% floor, even though it did well on our first test set. That test set was too easy: the two answers differed in obvious ways. Making the pairs differ by one detail, and testing on shapes the adapter had not seen, is what moved the numbers above.
- The adapter sees only the prompt and two answers, with no tools and no way to run the code, so short one-sided prompts are the hardest.

## Try it

1. Download any file from `adapters/`.
2. Check the hash as above.
3. Load it with the network's foundation model and engine (see the Telegraph docs), score a few pairs of your own, and see where it breaks. If it breaks somewhere interesting, open an issue with the pair.
