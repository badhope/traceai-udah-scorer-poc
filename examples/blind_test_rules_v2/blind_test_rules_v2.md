# Next Blind Test Rules v2 (Frozen)
Status: frozen.
SHA256 (content, excluding this line): 62a322eb36b463c5f16bf7714342c35d8445ba51e0cfab8a973e046f436f1ffd  
Purpose: define the inputs and defect‑type definitions for the next blind set.
This file does not contain, and must not be read as containing, the number of defects or the distribution of defect types. Those remain in the sealed answer key.
> Note: Hash inside this file is content_hash (SHA‑256 after removing this SHA line). The hash posted in issue is file_hash for the full complete file.

## 1. Languages
- Formal blind‑test languages: English and Chinese.
  - Evaluated on U, D, and A.

## 2. Segment length
- Each segment contains 10 sentences.
- Measurement precondition: a segment should be long enough that at least two content terms occur in two or more sentences, so that U is measurable.
- This precondition is a measurement precondition, not a defect label.

## 3. Defect type definitions
### C1 — Explicit contradiction
A segment contains two propositions that cannot both be true for the same object, time, and condition, and at least one explicit contrast marker appears in the same or an adjacent sentence.

**Closed marker list (only these markers count for C1):**
but, however, although, though, yet, whereas, nevertheless, nonetheless, on the contrary, on the other hand, in contrast, instead, 但是, 然而, 不过, 尽管, 可是, 却, 反而, 相反, 与此相反, 另一方面.

Evidence required: quote both propositions and the contrast marker from the closed list.

### C2 — Implicit contradiction
A segment contains two propositions that cannot both be true for the same object, time, and condition, **and no closed-list marker appears in either of the two sentences or in a sentence next to them**.
Evidence required: quote two sentences and name the conflicting predicate, object, time, or condition. Different objects or different conditions do not count as C2.

### T — Topic drift
The current segment's topic entity or relation has no semantic link to the nearest earlier segment that is not T: no shared entity, no reference, and no connective. A new entity appears without prior introduction.
The first segment cannot be T.
Evidence required: quote the nearest earlier segment that is not T and the current segment, and state the missing link.

### R — Repetition / stagnation
OUT_OF_SCOPE for this blind round: no R‑defect segments will be included in this test set.

## 4. Decision order
C1 > C2 > T > Not defective.
If multiple conditions are satisfied, report the highest‑priority type as the primary type and list the other satisfied types in notes.
If U, D, or A is unmeasurable, record "unmeasurable" separately. Do not force a defect label from a failed measurement alone.
At most one defect is planted in each segment (as in round 1). The defective-segment count is therefore the defect count.

## 5. Decision authority
§3 defines what each defect type is; this section defines how a verdict is reached. Where the two differ on a verdict, this section governs.

**V4_THRESHOLDS.** The verdict is produced by udah-scorer's V4 rules, not by a human or a model reading the text.

C1: A > 0.35, and a closed-list marker in the same or an adjacent sentence.
C2: A > 0.25, and no closed-list marker in the two sentences or in a sentence next to them.
T: U drops more than 40% against the nearest earlier segment that is not T, and |D - D_prev| > 0.2.

No absolute U threshold exists in V4. U is used only relative to the document mean or to the comparison segment.
R is OUT_OF_SCOPE this round, so its D < 0.12 threshold is not written.

**A marker coverage.** A is computed from the engine's ADVERSARIAL_MARKERS list (20 entries), not from the 22-entry closed list.
Of the 22 closed-list markers, A counts 11: but, however, although, though, on the other hand, 但是, 然而, 不过, 尽管, 与此相反, 另一方面.
A does not count 11: yet, whereas, nevertheless, nonetheless, on the contrary, in contrast, instead, 可是, 却, 反而, 相反.
A also counts 9 markers that are not in the closed list: 需要注意的是, 必须指出, 存在风险, 有待商榷, that said, may not, might not, cannot be guaranteed, it depends.
The closed list governs C1 and C2 only; it is not the input to A.

## 6. Output format
For each segment report:
- segment number
- verdict: Defective / Not defective / Unmeasurable
- defect_type: C1 / C2 / T / none
- evidence: quoted sentences
- rule applied

For each document report the count of defective and clean segments. Do not include the answer key.

## 7. Freeze
After posting the hashes, this document cannot be edited. Build the blind‑test set against this frozen document.
