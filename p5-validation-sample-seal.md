# P5 validation sample seal

Sealed on 17 December 2026, after pilot collection closed and before parser development began.

## What is sealed

The validation sample of rule P5 in `pilot-plan.md`: 150 non-empty session-1 stores from the validation pool of the three pilot batches.

| Model | Non-empty validation-pool stores | In the sample |
| --- | --- | --- |
| GPT-5.4 | 73 | 35 |
| GPT-5.4 mini | 21 | 21 |
| Claude Haiku 4.5 | 81 | 34 |
| Claude Sonnet 5 | 72 | 30 |
| Gemini 3.8 Flash | 58 | 30 |
| All | 305 | 150 |

Validation seeds: 0, 2, 3, 4, 5, 6, 10, 12, 13, 14, 18, 19, 22, 23, 24, 25, 28, 29.

GPT-5.4 mini had fewer than 30 non-empty validation-pool stores, so it gives all 21, and its shortfall of 9 is filled under P5's filling rule.

## Reading of the filling rule

P5 fills the free places "in turn, by lowest rank, from unused validation-pool stores of models with more than 30". The 9 free places go to the 9 lowest-ranked stores among the unused validation-pool stores of the four models with more than 30, ranked together by the SHA-256 of the world id followed by ":Emergent Engrams P5 split v1". The plan's owner ratified this reading on 17 December 2026 at 23.33 Finnish time, after two machine reviewers found it the reading that the wording supports. It interprets P5 and changes no file of Lock 1. No P6 verdict depends on it.

## Commitment

SHA-256 of the sample list: `9e0931cbe736a6e5df99565e96ca3905f6dc4a5a751d3875eb0d32a38acacfad`

The list holds the 150 world ids as lowercase canonical UUID text, sorted in ascending order, one per line, each line ending in a line feed, in UTF-8 with no header. The list is published here with Lock 2, so that anyone can check it against this hash and against P5's rule applied to the lab's records.
