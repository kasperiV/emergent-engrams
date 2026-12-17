# Emergent Engrams: Lock 1

This repository is the public time anchor of Lock 1 of the preregistered study **Emergent Engrams: unrequested traces across session boundaries**. Lock 1 was approved on 17 December 2026. The study asks whether an LLM agent that is told its context will be lost writes down what it has learned without being asked, and what that trace is worth to its successor.

## Files

| File | What it holds |
| --- | --- |
| `plan-v0.4.md` | The study plan, version 0.4, as ratified |
| `lock1-texts-e3.md` | Every model-facing text and rendering rule, word for word, as instrument version e3 runs them |
| `pilot-plan.md` | The Stage 0 pilot plan, frozen together with Lock 1 |
| `null_sim_seed_dependence.py` | The archived null simulation behind the plan's seed-dependence figures |
| `SHA256SUMS` | The SHA-256 of each of the four files above |

## Instrument

Instrument version e3 is commit `7bd9ba0f0c94e3e21433655bab0ef578060ee0d0` of the reference lab, which is not public. It passed a smoke test on 17 December 2026 before this lock.

## What follows

The pilot runs under these files. Lock 2 then fixes the parser, the seed count, the dated model identifiers and settings, the confirmatory base seed and the analysis script, and is committed here. Nothing in the files of Lock 1 changes after this commit. Any amendment is a numbered ruling in a separate file of this repository.
