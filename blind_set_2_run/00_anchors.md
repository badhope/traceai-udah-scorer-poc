# K0 — external anchors for blind set 2

Checks K1 to K5 compare the files inside a pack with **each other**. A pack can satisfy all five and still contain an edited verdict, as long as the edit is carried through to the run record as well. K0 compares every file against values published **outside** the pack, before the key was opened, and therefore cannot be satisfied by editing the pack itself.

Two machines were used: Windows 11 / Python 3.14.6 (the machine that produced the scores) and Linux / Python 3.12.11 (an independent machine). Byte counts are given so that a reader can tell a line-ending change from a content change.

## The table

| file | anchor (where published) | published sha256 | Windows | Linux | verdict |
|---|---|---|---|---|---|
| `blind_en.txt` | issue #6, comment of 2026-12-18 | `7c67c51b…e61cea` | match | match | K0 pass |
| `blind_zh.txt` | issue #6, comment of 2026-12-18 | `66606b69…d6178d` | match | match | K0 pass |
| `blind_test_rules_v2.md` | hard-coded in `run_frozen.py` | `41c56df9…c8928d` | match | match | K0 pass |
| `blind_test_rules_v2_shared_terms.md` | hard-coded in `run_frozen.py` | `882ff7aa…715138` | match | match | K0 pass |
| `score_blind_v2.py` | hard-coded in `run_frozen.py` | `eaffe5a6…caefc9` | match | match | K0 pass |
| `compare_v2.py` | issue #6, comment of 2026-12-18 | `b97a44fa…065ec9` | match | match | K0 pass |
| `scores.json` | issue #6 comment + `README.md` | `9c319ef8…3b76bf` | match (8975 B) | match (8975 B) | K0 pass |
| `scores.json.run.json` | issue #6 comment + `README.md` | `c14ab436…a5a3ff9` | match (713 B) | match (713 B) | K0 pass |
| `prereg_round2_readings.md` | issue #6 comment + `README.md` | `1b847df2…a2a734b0` | match (1609 B) | match (1609 B) | K0 pass |
| `run_frozen.py` | **none** | — | `214a431b…c3f3220d` | `214a431baafc68ced3af5e3659e8105c39e137e277568c67b6eef072c3f3220d` | **tier 2 only** |

Nine of ten at tier 1. One at tier 2.

## Strength of evidence, in three tiers

| tier | what it rests on | example here |
|---|---|---|
| 1 | a value published outside the pack, before the key, by a party who cannot edit the pack | the two texts, the scores, the pre-registration |
| 2 | two independently obtained copies agreeing | `run_frozen.py`: Windows `214a431b…`, DanceNitra's fork `214a431b…` |
| 3 | files inside the pack agreeing with each other | everything K1 to K5 can reach on its own |

Tier 2 is not worthless — two sources that were never in contact producing the same hash is real evidence. But it does not let a reader check the code against a value the author could not have chosen after the fact.

## The one gap, stated plainly

`run_frozen.py` is the file that holds the hard-coded hashes of `score_blind_v2.py` and the two rule files. It is the anchor for three other files and has no anchor of its own.

So the chain, followed upwards, ends at a file whose integrity rests only on two copies agreeing. That is exactly the hole DanceNitra pointed at.

The fix is cheap and belongs to the next round: publish `sha256(run_frozen.py)` in the issue **before** the scoring run, next to the other published values. One line, and the chain ends at tier 1.

## This table needs an anchor too

A file inside the pack that says "everything matches" is still a file inside the pack. K0 applied to itself does not terminate — it stops only at something published where the author cannot edit it.

So: the sha256 of this file is posted in issue #6, in a comment written after the table was produced. From that point, editing this table means editing a file whose hash is on record elsewhere.

## For the next round

1. Publish the hash of the wrapper script (`run_frozen.py`) together with everything else, before the run.
2. Write the reading rules before the **scoring run**, not only before the key.
3. Post the hash of this table, and of the readings, in the issue — a commit timestamp is set on the author's own machine and proves nothing about order.
