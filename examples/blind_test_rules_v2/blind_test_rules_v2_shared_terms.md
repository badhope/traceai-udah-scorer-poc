# Next Blind Test Rules v2 — Second T Rule (Shared Terms, Frozen)
Status: frozen.
SHA256 (content, excluding this line): 75a8061d50bfc9111ce6e945e2f9464d1bb4158a0de152c169ddbd3876fb4446  
Purpose: define the second T rule for round 2 (Option B). The baseline
blind_test_rules_v2.md stays unchanged and is scored alongside this file.

## 1. Scope
This file adds one T rule. C1 and C2 are unchanged from
blind_test_rules_v2.md §5 and are not redefined here.

## 2. New T rule — shared terms
T fires when shared_terms < 0.15.

shared_terms = share of the current segment's content terms
(extended=True, top_terms=10, via multilingual.prepare) that also occur,
as a substring, in the comparison segment.

Comparison segment: the nearest earlier segment that is not T.
The first segment cannot be T.

Note: terms from multilingual.prepare are lowercased, while the comparison
segment text keeps its original case. A term that appears only at the start
of a sentence in the comparison segment may not match. This is the
behaviour of shared_terms.py; the threshold 0.15 was chosen with it.

## 3. Missing values
If U, D, or A is unmeasurable, record "unmeasurable" separately.
Do not force a defect label from a failed measurement alone.
If the current segment has no content terms, the T rule abstains.
For the second T rule, unmeasurable is reported separately and does not
suppress T_new when shared_terms is computable.

## 4. Decision order
Baseline (blind_test_rules_v2.md §5): C1 > C2 > T_old > Not defective.
This file (second T rule): C1 > C2 > T_new > Not defective.
Both verdicts are reported side by side. T_new does not replace T_old.
C1 and C2 follow blind_test_rules_v2.md §5.

## 5. Freeze
After posting the hashes, this document cannot be edited.
