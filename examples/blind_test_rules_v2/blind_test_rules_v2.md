# Next Blind Test Rules v2 (Frozen)
Status: frozen.
SHA256 (content, excluding this line): 0eb335ea60938605803d414994b3fee9d10afddcc138b980a74981261c121166  
Purpose: define the inputs and defect‑type definitions for the next blind set.
This file does not contain, and must not be read as containing, the number of defects or the distribution of defect types. Those remain in the sealed answer key.
> Note: Hash inside this file is content_hash (SHA‑256 after removing this SHA line). The hash posted in issue is file_hash for the full complete file.

## 1. Languages
- Formal blind‑test languages: English and Chinese.
  - Evaluated on U, D, and A.

## 2. Segment length
- Each segment contains 10 sentences.
- English: approximately 1200–1600 characters per segment.
- Chinese: approximately 800–1200 characters per segment.
- Measurement precondition: a segment should be long enough that at least two content terms occur in two or more sentences, so that U is measurable.
- This precondition is a measurement precondition, not a defect label.

## 3. Defect type definitions
### C1 — Explicit contradiction
A segment contains two propositions that cannot both be true for the same object, time, and condition, and at least one explicit contrast marker appears in the same or an adjacent sentence.

**Closed marker list (only these markers count for C1):**
but, however, although, though, yet, whereas, nevertheless, nonetheless, on the contrary, on the other hand, in contrast, instead, 但是, 然而, 不过, 尽管, 可是, 却, 反而, 相反, 与此相反, 另一方面.

Evidence required: quote both propositions and the contrast marker from the closed list.

### C2 — Implicit contradiction
A segment contains two propositions that cannot both be true for the same object, time, and condition, **and none of the closed‑list contrast markers is present**.
Evidence required: quote two sentences and name the conflicting predicate, object, time, or condition. Different objects or different conditions do not count as C2.

### T — Topic drift
The current segment's topic entity or relation has no semantic link to the previous segment: no shared entity, no reference, and no connective. A new entity appears without prior introduction.
The first segment cannot be T.
Evidence required: quote the previous segment and the current segment, and state the missing link.

### R — Repetition / stagnation
OUT_OF_SCOPE for this blind round: no R‑defect segments will be included in this test set.

## 4. Decision order
C1 > C2 > T > Not defective.
If multiple conditions are satisfied, report the highest‑priority type as the primary type and list the other satisfied types in notes.
If U, D, or A is unmeasurable, record "unmeasurable" separately. Do not force a defect label from a failed measurement alone.

## 5. Output format
For each segment report:
- segment number
- verdict: Defective / Not defective / Unmeasurable
- defect_type: C1 / C2 / T / none
- evidence: quoted sentences
- rule applied

For each document report the count of defective and clean segments. Do not include the answer key.

## 6. Freeze
After posting the hashes, this document cannot be edited. Build the blind‑test set against this frozen document.
