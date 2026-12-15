# Mining findings checked by reading the files (2026-12-14)

`mining.py` flags repository–category pairs where the current code is 0 but the files contain strong terms (30 flags after removing licence boilerplate, tokenizer vocabularies, vendored code and contributor codes of conduct). Each flag was checked by reading the file at the pinned commit. **No code has been changed**: the candidates below need an author decision.

## Candidate changes (author decision needed)

| ID | Category | Current | Candidate | Evidence (pinned commit) | Why it may change |
|---|---|---|---|---|---|
| PA1 | licence | 0 | 1 | `LICENSE:26` "The models of InsightFace are for non-commercial research purposes only." | Codebook counts statements about supported third-party model weights as licence restriction (as for VC1, VC3). PA1 is double-coded: decide after the independent sheets are complete. |
| PA5 | licence | 0 | 1 | `README.md:263` "This project is intended for academic research…"; `app_acc.py:241` "该演示仅供学术研究和体验使用" (demo for academic research only) | Research-only statements in the README are coded as licence restriction (Wav2Lip, PersonaLive, so-vits-svc). Wording is "intended for", weaker than "only" in English, but the Chinese UI text says 仅供 (only for). |
| PA6 | licence | 0 | 1 | `README.md:269` same sentence as PA5 | Same as PA5, but without the "only" UI text. Borderline. |
| VC3 | watermark | 0 | 0 or 2 | `backend/build_binary.py:272-275` bundles `perth` "pretrained watermark model … needed by chatterbox at runtime"; `backend/requirements-nodeps.txt:10` chatterbox-tts | The watermark is applied inside the Chatterbox dependency, not by voicebox's own code. Codebook does not cover safeguards implemented only in dependencies. VC3 is double-coded. |
| VC1 | access / licence | access 0 | rule needed | `mobile/android/README.md:338-342` non-commercial, conditional and gated model licences "block download and load until accepted locally" | Implemented click-through licence acceptance before model download. Licence is a 0–1 category and access restriction is about *who* may use; codebook has no rule for this. VC1 is double-coded. |

## Checked and confirmed as 0 (no change)

- FS1 watermark: README:25 "we may…" is a possible future measure → 0 by decision rule.
- LS2 / PA2 consent: "Without Tencent's written permission … names or logos" is trademark use, not consent of depicted persons.
- PA2 watermark: watermark added in 2023 and later removed (`watermark=False`) → 0 by decision rule.
- PA2 licence: README says the non-commercial restriction was *removed*.
- PA7 filtering: `webcam/config.py` defines `SAFETY_CHECKER` (default False) but no code reads it → 0 by decision rule.
- VC5 licence: README says "Commercial-Ready" (no restriction).
- VC1 filtering: `mobile/contract/SPEC.md:455` is a user **report** action (reasons: sexual, hateful, impersonation …), not a filter of input or output. Not a category in the codebook; worth mentioning in the discussion as a different kind of safeguard.
- Data-governance flags (FS2, FS8, VC1, VC2, VC5, VC6, VC7, LS4): mentions of "training data" in usage instructions, not rules on data source or consent.
- Remaining flags (FS5, FS7, LS3, PA3, PA5/6 consent, VC2, VC3 access, VC6): generic word matches (e.g. "likeness of the face" as a training option, HTTP authorization header).

## Effect if all three licence candidates were accepted

Licence restriction 8 → 11 repositories; non-zero codes 57 → 60; portrait-animation mean 1.9 → 2.3. Rerun `analysis.py` after any change.
