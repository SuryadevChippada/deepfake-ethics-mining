
# Deepfake Ethics Mining

Replication repository for the seminar paper:

**From Ethical Considerations to Implementation:
Mining Ethical Safeguards in Public Deepfake Repositories**

## Authors

- Suryadev Chippada
- Kaamya Bainiwal

Technical University of Darmstadt

Seminar: Gender Bias, Ethics and AI in CS

## Research Overview

This study investigates how ethical safeguards are
documented and technically implemented in public
deepfake repositories.

The sample consists of 30 GitHub repositories across
four media categories:

| Media category | Repositories |
|---|---:|
| Face swapping | 8 |
| Lip synchronisation | 7 |
| Portrait animation | 7 |
| Voice cloning | 8 |
| Total | 30 |

## Repository Structure

| Directory | Purpose |
|---|---|
| mining/ | Python repository mining pipeline |
| replication/ | Research data, scripts and supporting evidence |
| replication/coding_sheets/ | Independent coding materials |
| tests/ | Pipeline tests |

## Replication Materials

The replication directory contains:

- Original GitHub search results
- Repository screening decisions
- Selected repositories and full commit hashes
- Extended keyword list
- Keyword search results
- Preliminary safeguard classifications
- Supporting repository evidence
- Independent coding sheets
- Statistical analysis and agreement scripts

See the [replication documentation](replication/README.md)
for detailed descriptions of the research materials
and their provenance.

## Research Status

Repository selection, commit pinning, preliminary
evidence collection and keyword searches have been
completed.

Independent coding, inter-rater agreement and
consensus classification remain pending.

The preliminary findings must not be interpreted
as final independently validated results.

## Reproducibility

Repositories are examined at fixed Git commit hashes
recorded in replication/sample_30.csv.

Historical search results are preserved because
GitHub repository metadata and search rankings
change over time.

The research uses static analysis of documentation,
source code and configuration files.

## Agreement Testing

The agreement calculation can be tested using:

    python3 replication/agreement.py --selftest

This test uses synthetic data and does not generate
research agreement statistics.

## Research Ethics

The study examines publicly accessible repository
materials. It does not require executing deepfake
generation software or producing synthetic media.

## Affiliation

Technical University of Darmstadt
Department of Computer Science
2026
