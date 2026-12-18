#!/usr/bin/env python3
"""score_blind_v2.py - score a blind set under the frozen rules, two T readings side by side.

Measurement layer: udah-scorer 0.2.1.

    from udah_scorer.measure import measure_text
    measure_text(segment, extended=True)

0.2.1 does not export measure_text from the package root; its __all__ omits it, so
`from udah_scorer import measure_text` raises ImportError. The line above is the
supported path. extended=True re-splits the text with multilingual.prepare, so
U.provenance.n_sentences is the sentence count the engine actually used.

The shared-terms function is the one in

    DanceNitra/traceai-udah-scorer-poc @ swe-agent-extract
    examples/blind_rules_v2_check/shared_terms.py
    sha256 2e931df295ea09f19fe2d2bb0697f0ebb64fa2b08a1d171a7c1d86a2f78cbc80

reproduced verbatim, not rewritten:

    share = lambda cur, ref: sum(t in ref[0] for t in cur[1]) / len(cur[1])

Three readings, each taken from the frozen text rather than from judgement:

  * C1 / C2  a closed-list marker anywhere in the segment counts. It is a segment-level
    test; the marker need not sit in the two conflicting sentences.
  * D_prev   the segment directly before the current one, whatever its verdict.
  * U drop   measured against the nearest earlier segment that is not T. The same holds
    for the shared-terms reference. Consequence, kept as the literal reading: once a
    segment is T it stops serving as a reference, so a run of T segments keeps
    comparing against an older non-T segment. It is not smoothed here.

Segment length is read from the rule file, not assumed. If the corpus does not match
the frozen sentence count, the run stops with BLOCKED unless --allow-length-mismatch is
given, which is for smoke runs only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from udah_scorer.measure import measure_text
from udah_scorer import multilingual, trajectory_v3_ultra as core

# Chosen from the threshold table in shared_terms.json. Do not move it here without
# moving it in the rule file first.
SHARED_TERMS_THRESHOLD = 0.15

TOP_TERMS = core.DEFAULT_TOP_TERMS  # 10

# The thresholds and the T_old formula below are copied from the baseline rule file, so a
# run is only comparable if that file is the frozen one. Checked, not trusted.
BASELINE_SHA256 = "41c56df9b0113953252d61cc2d37a878814b12e512360aec45fc3e86cbc8928d"
BASELINE_RULES = Path(__file__).with_name("blind_test_rules_v2.md")


def check_baseline() -> None:
    """Refuse to score if the baseline rule file is not the frozen 4741-byte file."""
    if not BASELINE_RULES.exists():
        raise SystemExit(f"BLOCKED: baseline rules missing: {BASELINE_RULES}")
    actual = hashlib.sha256(BASELINE_RULES.read_bytes()).hexdigest()
    if actual != BASELINE_SHA256:
        raise SystemExit(
            f"BLOCKED: baseline rules sha256 mismatch: {actual} != {BASELINE_SHA256}")

# Closed marker list, baseline section 3: 22 entries, 12 English + 10 Chinese.
MARKERS_EN = ["but", "however", "although", "though", "yet", "whereas", "nevertheless",
              "nonetheless", "on the contrary", "on the other hand", "in contrast", "instead"]
MARKERS_ZH = ["但是", "然而", "不过", "尽管", "可是", "却", "反而", "相反", "与此相反", "另一方面"]

# English is matched on word boundaries: a bare substring test lets "but" fire inside
# "attribute", "distribute" and "distributor", all three tested and all three mis-fired.
# Chinese has no word boundaries and keeps the substring test check_rules.py used.
_MARK_EN_RE = re.compile(
    r"\b(" + "|".join(re.escape(m) for m in sorted(MARKERS_EN, key=len, reverse=True)) + r")\b",
    re.IGNORECASE,
)


def markers_in(segment: str):
    """Every closed-list marker anywhere in the segment, in order of appearance."""
    found = [m.group(0) for m in _MARK_EN_RE.finditer(segment)]
    found.extend(m for m in MARKERS_ZH if m in segment)
    return found


def shared_terms(cur_text: str, ref_text: str):
    """Share of this segment's content terms that occur in the comparison segment.

    Verbatim behaviour of shared_terms.py:

        cur = multilingual.prepare(cur_text, core.DEFAULT_TOP_TERMS)
        ref = multilingual.prepare(ref_text, core.DEFAULT_TOP_TERMS)
        sum(t in ref[0] for t in cur[1]) / len(cur[1])

    ref[0] keeps the original case and cur[1] is lowercased, so a term capitalised at a
    sentence start in the reference does not match. That undercount is what the published
    threshold table was computed with. Kept exactly as is; do not "fix" it here.

    The original has no guard for an empty term list and raises ZeroDivisionError. That
    case returns None here and is reported as unmeasurable, not as a negative.
    """
    cur = multilingual.prepare(cur_text, TOP_TERMS)
    ref = multilingual.prepare(ref_text, TOP_TERMS)
    if not cur[1]:
        return None
    return sum(t in ref[0] for t in cur[1]) / len(cur[1])


def read_segments(path: Path):
    """Parse the corpus layout: a [N] header line, one body line, one blank line."""
    raw = path.read_text(encoding="utf-8").strip()
    out = []
    for block in re.split(r"\n\s*\n", raw):
        lines = [ln.strip() for ln in block.split("\n") if ln.strip()]
        if not lines:
            continue
        m = re.match(r"^\[(\d+)\]$", lines[0])
        if not m:
            raise SystemExit(f"BLOCKED: {path.name}: segment header not in [N] form: {lines[0]!r}")
        if len(lines) < 2:
            raise SystemExit(f"BLOCKED: {path.name}: segment {m.group(1)} has no body")
        out.append((int(m.group(1)), "\n".join(lines[1:])))
    if len(out) < 2:
        raise SystemExit(f"BLOCKED: {path.name}: need at least 2 segments, got {len(out)}")
    return out


def rule_sentence_count(rule_path: Path) -> int:
    """Read 'Each segment contains N sentences' from the frozen rule file."""
    if not rule_path.exists():
        raise SystemExit(f"BLOCKED: rule file not found: {rule_path}")
    text = rule_path.read_text(encoding="utf-8")
    m = re.search(r"Each segment contains\s+(\d+)\s+sentences", text)
    if not m:
        raise SystemExit(
            f"BLOCKED: {rule_path.name} has no 'Each segment contains N sentences' line")
    return int(m.group(1))


def score_one(path: Path, expected: int, allow_mismatch: bool):
    segments = read_segments(path)
    seen = []
    for _, text in segments:
        seen.append(measure_text(text, extended=True)["U"]["provenance"]["n_sentences"])
    bad = [(n, c) for (n, _), c in zip(segments, seen) if c != expected]
    if bad and not allow_mismatch:
        detail = ", ".join(f"segment {n}: {c}" for n, c in bad)
        raise SystemExit(
            f"BLOCKED: {path.name}: the rule file says {expected} sentences per segment, "
            f"the corpus gives {detail}. Resolve this before scoring; "
            f"--allow-length-mismatch is for smoke runs only.")

    rows = []
    prev_D = None
    last_non_t_old = None  # (index, U)
    last_non_t_new = None  # (index, text)

    for i, (n, text) in enumerate(segments):
        r = measure_text(text, extended=True)
        U, D, A = r["U"]["value"], r["D"]["value"], r["A"]["value"]
        markers = markers_in(text)
        marked = bool(markers)

        if i == 0:
            U_ref = None
            D_prev = None
            shared = None
        else:
            U_ref = last_non_t_old[1] if last_non_t_old else None
            D_prev = prev_D
            ref_text = last_non_t_new[1] if last_non_t_new else None
            shared = shared_terms(text, ref_text) if ref_text is not None else None

        # C1 and C2 read A and the marker only. U and D are not their inputs, so a failed
        # U or D does not make a measured A unusable: the label comes from a measurement
        # that succeeded, not "from a failed measurement alone" (baseline section 4). The
        # second rule file says the same in section 3: unmeasurable is reported separately
        # and does not suppress a verdict that is computable. Do not add a blanket
        # "not unmeasurable" guard here; it would discard real C1 / C2 hits on segments
        # where U happened to fail, which is common in the round-1 corpus.
        c1 = A is not None and A > 0.35 and marked
        c2 = A is not None and A > 0.25 and not marked
        old_ready = (i == 0) or all(x is not None for x in (U, U_ref, D, D_prev))
        new_ready = (i == 0) or shared is not None
        t_old = (i > 0) and old_ready and U < U_ref * 0.6 and abs(D - D_prev) > 0.2
        t_new = (i > 0) and new_ready and shared < SHARED_TERMS_THRESHOLD

        if c1:
            v_old = v_new = "C1"
        elif c2:
            v_old = v_new = "C2"
        elif t_old:
            v_old = "T"
        else:
            v_old = "Not defective" if (A is not None and old_ready) else "unmeasurable"
        if not c1 and not c2:
            if t_new:
                v_new = "T"
            else:
                v_new = "Not defective" if (A is not None and new_ready) else "unmeasurable"

        if v_old != "T":
            last_non_t_old = (n, U)
        if v_new != "T":
            last_non_t_new = (n, text)
        prev_D = D

        rows.append({
            "index": n,
            "n_sentences": r["U"]["provenance"]["n_sentences"],
            "U": U, "D": D, "A": A,
            "U_confidence": r["U"]["confidence"],
            "D_confidence": r["D"]["confidence"],
            "A_confidence": r["A"]["confidence"],
            "marker": marked,
            "markers": markers,
            "C1": c1, "C2": c2,
            "T_old": t_old, "T_new": t_new,
            "U_ref_baseline": U_ref,
            "D_prev": D_prev,
            "shared_terms": shared,
            "unmeasurable": U is None or D is None or A is None,
            "verdict_baseline": v_old,
            "verdict_new": v_new,
        })
    return rows, seen


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--en", required=True)
    ap.add_argument("--zh", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--rules", default=None,
                    help="rule file; default: blind_test_rules_v2.md next to this script")
    ap.add_argument("--allow-length-mismatch", action="store_true",
                    help="smoke runs only; never used for the frozen scoring run")
    args = ap.parse_args()

    rules = Path(args.rules) if args.rules else Path(__file__).with_name("blind_test_rules_v2.md")
    check_baseline()
    expected = rule_sentence_count(rules)

    en_rows, en_seen = score_one(Path(args.en), expected, args.allow_length_mismatch)
    zh_rows, zh_seen = score_one(Path(args.zh), expected, args.allow_length_mismatch)

    def tally(key, rows):
        out = {"C1": 0, "C2": 0, "T": 0, "Not defective": 0, "unmeasurable": 0}
        for row in rows:
            out[row[key]] = out.get(row[key], 0) + 1
        return out

    result = {
        "en": en_rows,
        "zh": zh_rows,
        "meta": {
            "udah_scorer_rule": "measure_text(segment, extended=True), udah-scorer 0.2.1",
            "rule_file": str(rules),
            "sentences_expected": expected,
            "sentences_observed": {"en": en_seen, "zh": zh_seen},
            "length_check": "skipped by --allow-length-mismatch" if args.allow_length_mismatch else "enforced",
            "shared_terms_threshold": SHARED_TERMS_THRESHOLD,
            "top_terms": TOP_TERMS,
            "counts_baseline": {"en": tally("verdict_baseline", en_rows),
                                "zh": tally("verdict_baseline", zh_rows)},
            "counts_new": {"en": tally("verdict_new", en_rows),
                           "zh": tally("verdict_new", zh_rows)},
        },
    }
    Path(args.out).write_text(
        json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

    print(f"rule file              {rules.name}")
    print(f"sentences per segment  rule {expected}, corpus en {sorted(set(en_seen))} zh {sorted(set(zh_seen))}")
    print(f"length check           {result['meta']['length_check']}")
    print(f"baseline  en {result['meta']['counts_baseline']['en']}")
    print(f"baseline  zh {result['meta']['counts_baseline']['zh']}")
    print(f"new rule  en {result['meta']['counts_new']['en']}")
    print(f"new rule  zh {result['meta']['counts_new']['zh']}")


if __name__ == "__main__":
    main()
