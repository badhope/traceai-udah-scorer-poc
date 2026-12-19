# Blind set 2 — submitted before the key is opened

This folder contains the scoring result of blind set 2, published **before** `answer_key.json` was opened.

Nothing here has been edited after submission. Each file's sha256 is listed below so that the copy you read can be checked against the copy that was submitted.

| file | bytes | sha256 | what it is |
|---|---|---|---|
| `scores.json` | 8975 | `9c319ef8a19bfd22303577c358a54893f73c0b733c2bedc155e235f6fe3b76bf` | verdict per document, both T rules, both languages |
| `scores.json.run.json` | 713 | `c14ab436c0646ded50f84f0056174f955f3069809675094f882ab79aae5a3ff9` | run record written by the wrapper: engine, hashes of inputs and rules, hash of the output |
| `prereg_round2_readings.md` | 1609 | `1b847df2f2ae2b71b4207415ebfe32ff75c1c6f15c127b61e14231dba2a734b0` | how the result will be read, written before the key |

## Order of events

1. The two texts, `answer_key.json`, `compare_v2.py` and `run_frozen.py` were prepared by DanceNitra; the two rule files and `score_blind_v2.py` are mine. All were hashed and published in issue #6 before the run.
2. These two output files were produced locally with `run_frozen.py` and pushed here.
3. `prereg_round2_readings.md` was written and pushed here.
4. Only then is `answer_key.json` expected to be published.

The commit timestamps in this folder are the record of that order.

## One thing to know before you re-run anything

`scores.json` contains `meta.rule_file`, which stores the **absolute path** of the rules directory on the machine that ran it. That path differs between machines, so the sha256 of `scores.json` is **not** reproducible across machines, even when every score is identical.

- File-level hash, as submitted: `9c319ef8…76bf`
- Hash after removing `meta.rule_file`: `c7bf40fbf719da5c9facba5ad238642b511e9a629dc041787b2c9a2ccf709abe`

Two independent runs (Windows / Python 3.14.6 and Linux / Python 3.12.11) agree on the second value and disagree on the first. Score-level reproducibility holds; whole-file reproducibility does not, and the only cause is that one path string.

## What the scores are, and are not

The scoring step involved no human or model judgement. `scores.json` is the output of the frozen script applied to the frozen inputs. The only decisions taken before it ran were the rules themselves, and those were written down and hashed beforehand.

## Environment

- engine `udah-scorer` 0.2.1, `files_sha256 = a0cbc919e8c9e2e1f272af4a10c4c4f723a247c9c68e11e2db15e3d24dd79566`
- Python 3.14.6 on Windows, miniconda base
- inputs: `blind_en.txt`, `blind_zh.txt` — hashes match the published values

## Not in this folder

`answer_key.json` and `comparison.json` belong to the reconciliation step and will be added only after the key is opened. Until then, nothing in this folder states which rule performed better.

