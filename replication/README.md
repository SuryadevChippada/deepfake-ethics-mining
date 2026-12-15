
# Deepfake Ethics Mining — Replication Materials

## Research Project

From Ethical Considerations to Implementation:
Mining Ethical Safeguards in Public Deepfake Repositories

Authors:
- Suryadev Chippada
- Kaamya Bainiwal

TU Darmstadt
Seminar: Gender Bias, Ethics and AI in CS

## Study Overview

This study examines ethical safeguards in 30 public
GitHub repositories across four media categories:

- Face swapping: 8 repositories
- Lip synchronisation: 7 repositories
- Portrait animation: 7 repositories
- Voice cloning: 8 repositories

The original repository search was conducted on
8 December 2026 at 19:37 UTC.

Repositories are examined at their pinned commits.
External websites and model cards are excluded.

## Repository Selection

| File | Description |
|---|---|
| search.py | Original 26 GitHub API queries |
| raw_search.json | Original search results |
| search500.py | Lower star threshold comparison |
| raw_search_500.json | Threshold comparison results |
| screen.py | Screening procedure |
| screening_log.csv | Screening decisions and reasons |
| sample.py | Stratified repository selection |
| sample_30.csv | Final sample and full commit hashes |
| verify.py | Repository content verification |
| clone_pinned.sh | Retrieve repositories at pinned commits |

## Keyword Search and Evidence Collection

| File | Description |
|---|---|
| keywords.tsv | Authoritative extended keyword list |
| keyword_search.py | Keyword search implementation |
| keyword_hits.csv | Keyword matches from 14 December 2026 |
| keyword_hits_summary.csv | Aggregated keyword matches |
| review_candidates.csv | Candidate cases for further review |
| mining.py | Structured repository mining |
| mining_results.csv | Repository-category mining results |
| mining_signals.csv | Candidate implementation signals |
| mining_report.md | Preliminary mining report |
| MINING_FINDINGS.md | Preliminary evidence assessments |

Keyword matches are candidate evidence rather than
confirmed ethical safeguards.

## Preliminary Classifications

| File | Description |
|---|---|
| codes_first_pass.csv | Historical AI-proposed classifications |
| evidence_first_pass.csv | Historical first-pass evidence |
| code_changes.csv | Recorded classification changes |
| codes_current.csv | Current preliminary classifications |
| evidence_current.csv | Supporting preliminary evidence |
| analysis.py | Analysis of preliminary classifications |

Historical screening decisions were initially proposed
with AI assistance. The original screening log is
preserved without modification.

The preliminary classifications are not final
independently validated research findings.

## Independent Coding

Both authors will independently assess all 30
repositories against ten safeguard categories.

Each author has a separate coding sheet containing
300 repository-category pairs.

The coding levels are:

- 0: No qualifying evidence found
- 1: Documented safeguard
- 2: Technically implemented safeguard

For level-2 safeguards, default activation and
implementation scope are assessed separately.

Default activation:
- on
- off
- unclear

Implementation scope:
- system-wide
- feature-scoped

Detailed instructions are provided in:

coding_sheets/CODING_INSTRUCTIONS.md

## Inter-Rater Agreement

After completing both independent coding sheets,
calculate agreement before discussing disagreements.

From the replication directory:

    python3 agreement.py \
      coding_sheets/coding_sheet_suryadev_chippada.csv \
      coding_sheets/coding_sheet_kaamya_bainiwal.csv \
      agreement_results.csv

The agreement script reports per-category and pooled
percentage agreement and unweighted Cohen's kappa.

Default activation and implementation scope agreement
are calculated separately for cases classified as
level 2 by both authors.

Run synthetic calculation tests using:

    python3 agreement.py --selftest

## Historical Materials

The following files describe the earlier proposed
10-repository double-coding procedure:

- coder_assignment.csv
- select_double_coding.py

They are retained for research traceability but are
superseded by the full-sample independent coding
procedure described above.

REPORT.md and the preliminary mining reports are
retained as historical research records.

## Current Research Status

- Repository selection: complete
- Commit pinning: complete
- Preliminary evidence collection: complete
- Preliminary classification: available
- Extended keyword search: complete
- Independent coding sheets: prepared
- Independent coding: pending
- Inter-rater agreement: pending
- Consensus classification: pending
- Final validated analysis: pending

All preliminary results remain subject to independent
verification and consensus classification.


## Publication Dataset and Reproducibility

The published keyword_hits.csv preserves all 33,145
keyword matches, including repository identifiers,
categories, search patterns, filenames and line numbers.

Raw text excerpts have been omitted to minimise
redistribution of third-party content and incidental
personal information.

To reproduce the original structured mining results,
retrieve the repositories at their pinned commits
and regenerate the complete keyword dataset using
keyword_search.py and keywords.tsv.

The metadata-only publication dataset must not be
used directly as input for mining.py.

The original complete dataset is retained separately.

### Restricted Excerpt Collections

The following generated files are retained privately
pending third-party content redistribution review:

- mining_results.csv
- mining_signals.csv
- mining_report.md

They can be regenerated using the supplied mining
scripts and the repositories at their pinned commits.

Their omission does not alter the preliminary
safeguard classifications or statistical analysis.
