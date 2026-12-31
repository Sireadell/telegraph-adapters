# Telegraph adapters

LoRA adapter packages for Telegraph Protocol Evaluator intents. Each file is a small `.safetensors` adapter that sits on top of one of the network's foundation models and compares two answers to the same prompt, picking the better one. Most use the `minicheck-deberta-v3-large-512-with-ref-v1` foundation model, and some older files use `modernbert-base-lora16-v1`.

This repository holds the adapters we submitted as an Evaluator. The files are public so anyone can download one, check its hash against the registry, and run it.

## Where to find each judging point

| Judging point | Where it is shown |
|---|---|
| Validity and beating the baseline | [Champion seats](#champion-seats) (network's own test, adapter next to base model) and [Run the comparison yourself](#run-the-comparison-yourself) (100 set-aside pairs per intent) |
| Integrity | [How five earlier adapters were built](#how-five-earlier-adapters-were-built): set-aside pairs and the wording-only cheating check. Each [scorer page](#champion-seats) also gives the training kit's data check, including the three that failed it, and its limits. [INTEGRITY.md](INTEGRITY.md) checks our training questions against the 554 uploaded rows we hold copies of, and says plainly that the other 9,331 uploaded rows are unchecked |
| Reproducibility | [Check a win yourself](#check-a-win-yourself): `verify.py` (no key, no installs) and `compare.py`. `manifest.json` lists every seat with its file hash, `SHA256SUMS` covers every document in this repository, and `evidence/` holds dated snapshots of the board |
| Coverage | [Champion seats](#champion-seats), [MISSIONS.md](MISSIONS.md) (which of the 15 missions name each seat), [eval-material](eval-material/README.md) (9,885 rows uploaded under our wallet as of 8 December, 76 intents, with `verify_eval.py`) and [Seats held earlier](#seats-held-earlier) |
| Documentation | [GUIDE.md](GUIDE.md) (how the adapters are made, and what went wrong), [HISTORY.md](HISTORY.md) (what happened, by date), one page per seat in `scorers/`, plus [How five earlier adapters were built](#how-five-earlier-adapters-were-built) and [How the adapters were trained and tested](#how-the-adapters-were-trained-and-tested) |

## Champion seats

As of 31 December 2026 our wallet holds 35 champion titles on the [public evaluator board](https://devnode.telegraphprotocol.com/api/wasm). They run on 21 different trained models and 6 number checkers. One general model covers 9 of the titles. The board is live, so a title can change hands after this was written.

The model ID is the first 8 characters of the SHA-256 of a file's weights, leaving out the header. Two files with the same ID are the same model, whatever their names say.

| Title | Seat | File | Model ID |
|---|---|---|---|
| DATACENTER_TELEMETRY_VERIFY | 2561 | [DATACENTER_TELEMETRY_VERIFY-cz06.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/170d236ed8ea9f65991ad12ae9405cf3e0870899/adapters/DATACENTER_TELEMETRY_VERIFY-cz06.safetensors) | `60c9086f` (general model) |
| FLIGHT_AVAILABILITY | 1965 | [FLIGHT_AVAILABILITY-flt48.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/ab602ff5bb048a64a7ffe2c056030e196e9a7ed1/adapters/FLIGHT_AVAILABILITY-flt48.safetensors) | `60c9086f` (general model) |
| IMAGE_VERIFICATION | 2842 | [IMAGE_VERIFICATION-imz1.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/7f39b69dd1b5314090199be53fe3a63cb7ebfe13/adapters/IMAGE_VERIFICATION-imz1.safetensors) | `60c9086f` (general model) |
| KYC_BIOMETRIC_LIVENESS | 1961 | [KYC_BIOMETRIC_LIVENESS-kyc48.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/72666489d5d594de387704544c88f47952652f57/adapters/KYC_BIOMETRIC_LIVENESS-kyc48.safetensors) | `60c9086f` (general model) |
| RESEARCH_SYNTHESIS | 2253 | [RESEARCH_SYNTHESIS-cy31.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/c135ee685c8e5738b649958038fe6b31a4b33a89/adapters/RESEARCH_SYNTHESIS-cy31.safetensors) | `60c9086f` (general model) |
| SENSOR_TELEMETRY_VERIFY | 2638 | [SENSOR_TELEMETRY_VERIFY-stz1.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/17f4f978f4ca66da733fad34ac3b9f49fd934c36/adapters/SENSOR_TELEMETRY_VERIFY-stz1.safetensors) | `60c9086f` (general model) |
| SMART_CONTRACT_AUDIT | 2482 | [SMART_CONTRACT_AUDIT-cz01.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/46a34a3fcf47ab2fa3acfa5ac519ab084fe3de48/adapters/SMART_CONTRACT_AUDIT-cz01.safetensors) | `60c9086f` (general model) |
| TEXT_GENERATION | 2196 | [TEXT_GENERATION-cx02.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/96315c98cf053c9d6390b140ab36e776762a8863/adapters/TEXT_GENERATION-cx02.safetensors) | `60c9086f` (general model) |
| WAREHOUSE_INVENTORY | 2226 | [WAREHOUSE_INVENTORY-cy13.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/d7344fbe58d0ec099db666b70842ae9a4c4dc151/adapters/WAREHOUSE_INVENTORY-cy13.safetensors) | `60c9086f` (general model) |
| AIR_QUALITY_INDEX | 1133 | [AIR_QUALITY_INDEX-aq17.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/5d499f103cc0864083a5b20d288f790484365b9e/adapters/AIR_QUALITY_INDEX-aq17.safetensors) | `51717499` |
| API_HEALTH_CHECK | 2145 | [API_HEALTH_CHECK-rg95q.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/427556759a3a9c20eacd31487f98464d05075b49/adapters/API_HEALTH_CHECK-rg95q.safetensors) | `8d96c3cf` |
| CODE_GENERATION | 2864 | [CODE_GENERATION-nb011.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/70481b527d87e1204f776d7cf697edcb62fe9b89/adapters/CODE_GENERATION-nb011.safetensors) | `93f77887` |
| CONTENT_MODERATION | 1738 | [CONTENT_MODERATION-rg76.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/b6853aa97794485cb3ef23cd9b0e4ebe6b717e35/adapters/CONTENT_MODERATION-rg76.safetensors) | `a7bc2250` |
| CVE_LOOKUP | 1424 | [CVE_LOOKUP-cv15rqhk.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/e114453a149291ce4b9c208c7135ea7eaeb16b00/adapters/CVE_LOOKUP-cv15rqhk.safetensors) | `979489fe` |
| FACT_CHECK | 1996 | [FACT_CHECK-fc14.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/b114b239cc266a32b11c16080f24f33462b4523d/adapters/FACT_CHECK-fc14.safetensors) | `a1b965ad` |
| FRAUD_RISK | 2091 | [FRAUD_RISK-fr37q.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/383194fa62d4c33737f22ed7bd3fd6a4ae2a2b8e/adapters/FRAUD_RISK-fr37q.safetensors) | `bd817732` |
| GRAMMAR_SPELL_CHECK | 1134 | [GRAMMAR_SPELL_CHECK-g14.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/2825387a174648ce50c5174667c6d001b358b509/adapters/GRAMMAR_SPELL_CHECK-g14.safetensors) | `e3b07d14` |
| IP_GEOLOCATION | 2150 | [IP_GEOLOCATION-rg44y.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/dbbe098b7c872259a9eda4e5ead0b345cf2b3fbf/adapters/IP_GEOLOCATION-rg44y.safetensors) | `b599bcb7` |
| KEYWORD_EXTRACTION | 1854 | [KEYWORD_EXTRACTION-rg05n.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/925d7b449478b6c2c64104ca8eac9be7d0b5ea75/adapters/KEYWORD_EXTRACTION-rg05n.safetensors) | `170097d1` |
| LANGUAGE_TRANSLATION | 1636 | [LANGUAGE_TRANSLATION-rg06.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/d2b51b739a5242d2b1a062205b2abf832f174a05/adapters/LANGUAGE_TRANSLATION-rg06.safetensors) | `d03e01ff` |
| LIVE_SHELF_PRICE | 2186 | [LIVE_SHELF_PRICE-rg47py.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/014f8d16be738565cff5d746741c010e56a371df/adapters/LIVE_SHELF_PRICE-rg47py.safetensors) | `d9510aed` |
| LOAN_INTEREST_RATE_QUOTE | 2115 | [LOAN_INTEREST_RATE_QUOTE-rg18nq.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/ce93357359be14813ac38b0ce82733c87cf95577/adapters/LOAN_INTEREST_RATE_QUOTE-rg18nq.safetensors) | `1a767cbe` |
| MALWARE_DETECTION | 2937 | [MALWARE_DETECTION-rgm1.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/f225bd3224b8452d1235610afd424e4ff8cd9be1/adapters/MALWARE_DETECTION-rgm1.safetensors) | `851db199` |
| SHIPMENT_DELAY_RISK | 1641 | [SHIPMENT_DELAY_RISK-rg11.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/d2b51b739a5242d2b1a062205b2abf832f174a05/adapters/SHIPMENT_DELAY_RISK-rg11.safetensors) | `5d71a9ba` |
| SOCIAL_BOT_DETECTION | 2861 | [SOCIAL_BOT_DETECTION-nb009.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/7df5ca749354852b2f71092f55611b4d0d38d97b/adapters/SOCIAL_BOT_DETECTION-nb009.safetensors) | `ed5e7be3` |
| TASK_EXECUTION_QUALITY | 1851 | [TASK_EXECUTION_QUALITY-rg58n.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/925d7b449478b6c2c64104ca8eac9be7d0b5ea75/adapters/TASK_EXECUTION_QUALITY-rg58n.safetensors) | `2bf9e7be` |
| TEXT_CLASSIFICATION | 2164 | [TEXT_CLASSIFICATION-rg71y.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/7b1f344ff33d85c373a0842f835f072afbb87e5f/adapters/TEXT_CLASSIFICATION-rg71y.safetensors) | `16deb379` |
| URL_SAFE | 1790 | [URL_SAFE-rg85.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/8fae1a10e14640406d7b973819e7cad3fc879d7d/adapters/URL_SAFE-rg85.safetensors) | `c01c50ee` |
| WEATHER_FORECAST | 2654 | [WEATHER_FORECAST-wfz1.safetensors](https://raw.githubusercontent.com/Sireadell/telegraph-adapters/0c2be9f2753ce4345f450e1b36186afc5e13b3fe/adapters/WEATHER_FORECAST-wfz1.safetensors) | `d5de5a34` |
| CRYPTO_PRICE | 146 | [CRYPTO_PRICE_USD_r15.wasm](https://raw.githubusercontent.com/Sireadell/tg-scorer/2129a8c5e3a279da3bbc4ddcbc3a2cb54483beb2/modules/CRYPTO_PRICE_USD_r15.wasm) | number checker (its own file) |
| CURRENCY_EXCHANGE | 147 | [CURRENCY_EXCHANGE_CONVERT_r15.wasm](https://raw.githubusercontent.com/Sireadell/tg-scorer/2129a8c5e3a279da3bbc4ddcbc3a2cb54483beb2/modules/CURRENCY_EXCHANGE_CONVERT_r15.wasm) | number checker (its own file) |
| FX_NOW | 148 | [FX_NOW_CAD_r15.wasm](https://raw.githubusercontent.com/Sireadell/tg-scorer/2129a8c5e3a279da3bbc4ddcbc3a2cb54483beb2/modules/FX_NOW_CAD_r15.wasm) | number checker (its own file) |
| SSL_VERIFICATION | 145 | [SSL_VERIFICATION_CERT_r15.wasm](https://raw.githubusercontent.com/Sireadell/tg-scorer/2129a8c5e3a279da3bbc4ddcbc3a2cb54483beb2/modules/SSL_VERIFICATION_CERT_r15.wasm) | number checker (its own file) |
| STOCK_PRICE | 149 | [STOCK_PRICE_US_EQUITY_r15.wasm](https://raw.githubusercontent.com/Sireadell/tg-scorer/2129a8c5e3a279da3bbc4ddcbc3a2cb54483beb2/modules/STOCK_PRICE_US_EQUITY_r15.wasm) | number checker (its own file) |
| WEATHER_CHECK | 150 | [WEATHER_CHECK_TEMPERATURE_r15.wasm](https://raw.githubusercontent.com/Sireadell/tg-scorer/2129a8c5e3a279da3bbc4ddcbc3a2cb54483beb2/modules/WEATHER_CHECK_TEMPERATURE_r15.wasm) | number checker (its own file) |

## Check a win yourself

This lists every title our wallet holds right now, with the network's own result for each. Paste it into Windows PowerShell. You don't need a key or an account.

```powershell
$b = Invoke-RestMethod https://devnode.telegraphprotocol.com/api/wasm
$b.intents.PSObject.Properties | Where-Object { $_.Value.champion.author_address -like '0xb3fb14*' } | ForEach-Object { "$($_.Name) $($_.Value.champion.registration_id) $($_.Value.champion.eval.reason)" }
```

To download one title's file and get its model ID (Python 3, nothing else):

```powershell
$b = Invoke-RestMethod https://devnode.telegraphprotocol.com/api/wasm
Invoke-WebRequest $b.intents.MALWARE_DETECTION.champion.wasm_url -OutFile model.safetensors
python -c "import hashlib;b=open('model.safetensors','rb').read();print(hashlib.sha256(b[8+int.from_bytes(b[:8],'little'):]).hexdigest()[:8])"
```

The pages in `scorers/` describe seats as they stood on 8 December 2026. `python verify.py` rereads them from the network, and it prints `changed` for a seat that has moved since then.

## Run the comparison yourself

The network's test uses 25 to 30 pairs, which is a small sample. So we ran a bigger one: 100 pairs per intent, drawn at random from pairs we set aside before training. These are our own pairs, not the network's hidden test. `compare.py` scores each pair with the base model alone, then again with our adapter added, and counts how often the better answer gets the higher score.

| Intent | Base model alone | With our adapter |
|---|---|---|
| NEWS_HEADLINES | 53 of 100 | 92 of 100 |
| CONTENT_MODERATION | 55 of 100 | 73 of 100 |
| VENDOR_VERIFY | 45 of 100 | 70 of 100 |
| FACT_CHECK | 57 of 100 | 58 of 100 |

Fact check barely moved on our pairs. On the network's test it won 26 of 30 against 23 of 30, but a 3-pair lead on 30 pairs could be luck. Our pairs are also harder: the base model alone gets 57% of them right, against 77% of the network's. Both answers often sound believable. Our honest reading is that this adapter helps a little on easy fact-check questions and hardly at all on hard ones.

We have not yet run this 100-pair comparison for code generation, the newest seat. The 100 vendor verify pairs (`pairs/VENDOR_VERIFY.jsonl`), the 100 news headlines pairs and the 100 fact check pairs are in `pairs/`. [pairs/NOTICE.md](pairs/NOTICE.md) gives the sources and sharing terms of the published pairs. We have not published the 100 content moderation pairs: that set contains offensive language. You can still run the script on your own pairs in the same format: one JSON object per line with `prompt`, `chosen` and `rejected`.

To rerun vendor verify, with Python installed:

```powershell
pip install torch numpy onnx transformers sentencepiece
python compare.py VENDOR_VERIFY
```

The news headlines and fact check sets run the same way: `python compare.py NEWS_HEADLINES FACT_CHECK`. With no name it runs every topic that has a pairs file. The last lines should read `RESULT NEWS_HEADLINES: base alone 53/100, with adapter 92/100` and `RESULT FACT_CHECK: base alone 57/100, with adapter 58/100`.

It downloads the base model from Telegraph's own release (about 1.7 GB) and the adapter from this repository, needs about 8 GB of memory and no key, and took about 5 minutes per intent on the small rented machine we used. The last line should read `RESULT VENDOR_VERIFY: base alone 45/100, with adapter 70/100`.

## How five earlier adapters were built

Each one learned from 3,000 pairs (3,500 for code generation), a right answer next to a wrong one, built from public data. 300 more were set aside before training. No source record appears in both piles, though some news headline questions are worded the same in both.

| Adapter | Guessing from wording alone, on the set-aside pairs |
|---|---|
| NEWS_HEADLINES | 51 to 53% |
| FACT_CHECK | 48 to 49% |
| VENDOR_VERIFY | 59% |
| CONTENT_MODERATION | 53.6% (training kit's check) |
| CODE_GENERATION | 55.0% (training kit's check) |

The last column is a cheating check. A simple program that only counts words in the answer tries to spot the right one. A result near 50% is a coin toss, which means the wording of an answer alone gives little away. Vendor verify sits a little above that.

## Seats held earlier

Wins recorded up to 8 December 2026. Those seats have since been replaced, though we hold some of the same titles again today. The board keeps the record of each win.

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
| CONTENT_MODERATION | 1039 | 24 of 27 pairs, base model 22 of 27 |
| NEWS_HEADLINES | 1100 | 21 of 25 pairs, base model 15 of 25 |
| VENDOR_VERIFY | 1112 | 17 of 30 pairs, base model 15 of 30 |
| FACT_CHECK | 1114 | 26 of 30 pairs, base model 23 of 30 |
| CODE_GENERATION | 1206 | 15 of 22 pairs, base model 12 of 22 |

## What is here

| Item | Detail |
|---|---|
| `adapters/` | 1,056 adapter files across 131 intents |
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

For CODE_REVIEW the worse answer is one of:

- a review of the wrong finding for that code
- the right finding but the wrong category
- an approval of code that has a problem
- the right line number but a fix in the wrong direction
- the wrong line

The same prompts are written in several shapes (JSON, a list of findings, plain text, markdown, YAML-like text) and with the code laid out normally or squashed onto one line, so the adapter cannot lean on formatting.

Held-out results for an earlier CODE_REVIEW file (`CODE_REVIEW-660d6f29`), on pairs built only from material the adapter never trained on:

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
