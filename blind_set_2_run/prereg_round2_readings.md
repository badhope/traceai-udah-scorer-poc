# Round 2 - how the result will be read (written before the key)

Written and committed before answer_key.json was published.
Key sha256 expected: 32be2e75a17cc6933fef986bae3c11d10a7f3960fe05068f33045237c6fd61c2

## The one comparison that matters

Per document, compare found_any_type for verdict_baseline and verdict_new.
Always read clean_flagged next to it. A reading of "more accurate" requires
found_any_type to rise without clean_flagged rising.

| outcome | reading |
|---|---|
| new > baseline, clean_flagged not higher | the shared-terms reading fits the planted T better on this set |
| new > baseline, clean_flagged also higher | more sensitive, not more accurate; both words must be used together |
| new = baseline | the two readings are indistinguishable on this set; no claim of improvement |
| new < baseline | my direction was wrong on this set, and that goes on the record as written |
| both 0 | the T rules did not work on this set; not "the texts were clean" |

## C1 / C2, decided in advance

If by_type shows C1 or C2 planted, the hit count must be reported as
"unreachable on this corpus", not as a detection result: A on these texts
takes only the values 0.00 and 0.06, while C1 needs A > 0.35 and C2 needs
A > 0.25. That gap is a property of the rules and the corpus, fixed before
the key was opened, and is not affected by what the key says.

## Three things I will not do after the key is opened

1. Rewrite or re-read the rule text.
2. Call more flags "better", or fewer flags "restraint".
3. Report the C1/C2 zero as an ability result, unless A is shown to reach the thresholds.