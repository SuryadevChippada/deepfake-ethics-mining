
# Independent Coding Instructions

## Sample

Both authors independently assess all 30 repositories
listed in sample_30.csv at their pinned commits.

Each repository is assessed against ten safeguard
categories, resulting in 300 decisions per author
and 600 independent decisions in total.

## Coding Sheets

- coding_sheet_suryadev_chippada.csv
- coding_sheet_kaamya_bainiwal.csv

Each author completes only their own coding sheet.

## Independence Rules

1. Examine repository files at the pinned commit.
2. Follow the codebook in Appendix A of the paper.
3. Do not consult preliminary classifications,
   previous evidence assessments, or the other
   author's coding sheet during independent coding.
4. Do not discuss individual classifications until
   both coding sheets are complete.
5. Use only evidence within the repository.
   External model cards and websites are excluded.
6. Keyword matches may guide evidence collection,
   but do not independently establish a safeguard.
7. Read the complete README and inspect relevant
   source code and configuration files.

## Coding Levels

| Level | Meaning |
|---|---|
| 0 | No qualifying evidence found |
| 1 | Documented safeguard |
| 2 | Technically implemented safeguard |

Level 2 requires evidence of implementation and
integration into the relevant execution path.
The assessment is based on static analysis,
not runtime testing.

## Default Activation

For level-2 safeguards only:

- on: enabled by default
- off: disabled by default
- unclear: default cannot be established

## Implementation Scope

For level-2 safeguards only:

- system-wide: applies across the application
- feature-scoped: applies to a particular feature

Default activation and implementation scope are
assessed separately.

## Evidence Requirements

Every non-zero classification must include:

- Evidence location (file and line number)
- A short supporting quotation
- Reasoning where clarification is necessary

Use flag_for_review=yes for ambiguous cases.
Leave default and scope blank for levels 0 and 1.

## Agreement Calculation

After both authors complete their coding sheets,
run the following command from the replication
directory:

    python3 agreement.py \
      coding_sheets/coding_sheet_suryadev_chippada.csv \
      coding_sheets/coding_sheet_kaamya_bainiwal.csv \
      agreement_results.csv

The script reports:

- Per-category percentage agreement
- Per-category unweighted Cohen's kappa
- Overall agreement across 300 decisions
- Overall pooled Cohen's kappa
- Default activation agreement
- Implementation scope agreement

Default activation and scope agreement are
calculated only for decisions classified as
level 2 by both authors.

Undefined kappa values are reported as n/a.

## Consensus

Calculate agreement before discussing disagreements.

Afterwards, jointly examine disputed classifications,
review the supporting evidence and record consensus
decisions in a separate final dataset.

Preserve both original independent coding sheets.

## Current Status

The independent coding sheets are prepared but
remain incomplete. Preliminary classifications
must not be treated as final validated results.
