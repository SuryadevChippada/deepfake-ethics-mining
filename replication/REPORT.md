> **Historical research report**
>
> This document records an earlier stage of the study.
> Its manuscript page count, coding-sheet dimensions,
> coding assignments and outstanding tasks have been
> superseded by the current second-draft methodology.
>
> For the current procedure and research status, see
> [README.md](README.md) and
> [REVISION_LOG.md](REVISION_LOG.md).

# Report: methodology update and repository mining (14 December 2026)

Backup made before any change: `Gender Bias/backup 2026-12-14 before methodology update/` (copies of `2nd Draft` and `2nd Draft replication`).

## 1. Completed

| # | Decision | What was done |
|---|---|---|
| 1 | Both authors reviewed all 135 screening decisions | `screening_log.csv` is byte-identical to the 8 December version, so **0 decisions changed**. The paper now says "Both authors then checked every screening decision; no decision was changed." The file has no reviewer columns, so the review itself is documented only by the authors' statement. |
| 2 | GitHub-only evidence | Evidence-sources paragraph rewritten; all mentions of linked model pages removed (levels, codebook, RQ3, recommendations, threats, pilot). A limitation was added: model-page licences and gating are not covered. |
| 3 | Default classes on / off / feature-scoped, ambiguous cases flagged | Rule added to the paper and the codebook. Flagged: FS6 (SimSwap logo: on in CLI scripts, off in `predict.py`) and VC1 (AudioSeal watermark only when the optional package is installed). |
| 4 | One authoritative bilingual keyword list | `keywords.tsv` (all ten categories, English + Chinese + file-name patterns). `keyword_search.py` reads only this file. `keywords.txt` deleted. Rerun on all 30 pinned repositories: 33,145 matching lines. Appendix B is generated from `keywords.tsv`. |
| 5 | Ten non-pilot repositories for independent double coding | `select_double_coding.py` → FS3, FS6, LS2, LS3, PA1, PA4, VC1, VC3, VC5, VC8 (all four media types, 9 of 10 categories with non-zero codes; access restriction has none). Table 2 asterisks updated. |
| 6 | Two blank coding sheets | `coding_sheets/coding_sheet_suryadev_chippada.csv`, `coding_sheets/coding_sheet_kaamya_bainiwal.csv` (100 empty rows each) and `CODING_INSTRUCTIONS.md`. |
| 7 | Agreement script | `agreement.py`: per-category Cohen's kappa, percent agreement, pooled agreement, default agreement on shared level-2 codes; validates the sheets; `--selftest` passes. It refuses the blank sheets, so no agreement values have been produced. |
| 8 | LivePortrait privacy level 2 | Kept: `readme.md:216`, `assets/docs/changelog/2024-07-10.md:12`, `src/live_portrait_pipeline.py:143-145` create the face-free template by default. The paper notes the driving video is not deleted. |
| 9 | LatentSync data governance → 0 | Done (README:79 concerns demo videos only). LatentSync licence also → 0 (only evidence was the external OpenRAIL++ model page; repo LICENSE is Apache-2.0). |
| 10 | Results affected | See section 3. All numbers in the paper were updated. |
| + | Full repository mining | `mining.py` → `mining_results.csv`, `mining_signals.csv`, `mining_report.md`; 30 review flags checked by hand in `MINING_FINDINGS.md`. |

## 2. Verified

- All 30 clones are at their pinned commits (text-only, no code executed).
- `analysis.py` reproduces every number now in the paper from `codes_current.csv`.
- `main.tex` compiles without errors, overfull boxes or undefined references (14 pages, 40 references). Title unchanged; AI disclosure subsection empty.
- `agreement.py --selftest` passes; blank sheets are rejected.

## 3. Results changed by the approved decisions

| Result | Before | Now |
|---|---|---|
| Repositories with ≥1 safeguard | 23 | 22 (LatentSync now has none) |
| Non-zero codes | 59 (20%) | 57 (19%) |
| Level 1 / level 2 | 51 / 8 | 49 / 8 |
| Licence restriction | 9 | 8 |
| Data governance | 5 | 4 |
| Lip-sync mean categories | 1.7 | 1.43 (now lowest) |
| 2024+ mean (without VC1/VC3) | 2.4 (1.7) | 2.25 (1.5) |
| Spearman ρ, all | 0.37, p = 0.046 | 0.33, permutation p = 0.074 (**no longer significant**) |
| Spearman ρ, without VC1/VC3 | 0.22, p = 0.27 | 0.17, p = 0.39 |
| Permissive licence mean (without licence category) | 1.7 (1.6) | 1.6 (1.5) |

Also changed in the text: abstract, introduction, licence-restriction forms (now two), RQ1/RQ3 summaries, discussion ("not significant"), conclusions, codebook rows and "Decisions on borderline cases".

## 4. Repository mining: candidate changes (not applied)

From `MINING_FINDINGS.md`. None of these was approved, so no code was changed:

- **PA1 licence 0 → 1?** LICENSE says the InsightFace models are for non-commercial research only (third-party weight statement; the codebook counts these).
- **PA5 licence 0 → 1?** README "intended for academic research", UI "仅供学术研究" (academic research only).
- **PA6 licence 0 → 1?** Same README sentence (borderline).
- **VC3 watermark:** the Chatterbox dependency applies a Perth watermark; the codebook has no rule for safeguards inside dependencies.
- **VC1:** click-through acceptance of model licences before download; the codebook has no rule for it.

If PA1, PA5 and PA6 were accepted: 11 licence restrictions and 60 non-zero codes, and the portrait-animation mean would be 2.3. **PA1, VC1 and VC3 are double-coded**: decide only after the independent sheets are complete.

## 5. Still needs manual work

1. Both authors fill in their coding sheets independently. **Do not open** `codes_*`, `evidence_*`, `mining_*`, `MINING_FINDINGS.md`, `review_candidates.csv` or Table 4 for these ten repositories first.
2. Run `python3 agreement.py coding_sheets/coding_sheet_suryadev_chippada.csv coding_sheets/coding_sheet_kaamya_bainiwal.csv agreement_results.csv` and enter the values in Section 3.3.
3. Each author checks their non-double-coded repositories, using `review_candidates.csv` and `MINING_FINDINGS.md`; record changes in `code_changes.csv`; rerun `analysis.py` and update the numbers.
4. Decide on FS6 and VC1 default flags and on the five mining candidates.
5. A native speaker should verify the Chinese keywords in `keywords.tsv` (proposed by Claude).
6. Write the AI disclosure subsection (left empty on purpose).
7. Update the GitHub replication repository with these files.

## 6. TODOs in main.tex

Removed (task done): screening check, linked-model-pages list, default rules (replaced by a narrower flag-review TODO), keywords.txt mismatch, blind-coding decision, borderline codes.

Remaining (3):
1. Review the flagged default attributes (FS6, VC1).
2. Run `agreement.py` on the completed sheets and add agreement values and changed-code counts.
3. Update Table 4 and all result numbers after the checks and the double coding.
