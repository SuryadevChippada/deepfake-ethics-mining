"""Independent inter-rater agreement for 30 repositories.

Reports category-level and pooled Cohen's kappa, percentage
agreement, default activation agreement and implementation scope
agreement. Incomplete or invalid coding sheets are rejected.
"""

import csv
import sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent

CATEGORIES = (
    "consent",
    "privacy",
    "licence",
    "disclaimer",
    "labelling",
    "watermark",
    "filtering",
    "access",
    "data",
    "safety_doc",
)

LEVELS = {"0", "1", "2"}
DEFAULTS = {"on", "off", "unclear"}
SCOPES = {"system-wide", "feature-scoped"}


def kappa(a, b):
    """Return observed agreement and unweighted Cohen's kappa."""
    if len(a) != len(b) or not a:
        raise ValueError("Expected equal, non-empty label lists")

    n = len(a)
    observed = sum(x == y for x, y in zip(a, b)) / n

    ca = Counter(a)
    cb = Counter(b)

    expected = sum(ca[label] * cb[label] for label in ca.keys() | cb.keys()) / (n * n)

    if expected == 1:
        return observed, None

    return observed, (observed - expected) / (1 - expected)


def load_sample():
    """Load the original pinned repository sample."""
    with (BASE / "sample_30.csv").open(encoding="utf-8-sig", newline="") as f:
        records = list(csv.DictReader(f))

    sample = {r["id"]: (r["repository"], r["commit"]) for r in records}

    if len(records) != 30 or len(sample) != 30:
        raise ValueError("Expected 30 unique repositories")

    return sample


def load(path, sample):
    """Validate and load one completed coding sheet."""
    rows = {}

    required = {
        "id",
        "repository",
        "commit",
        "category",
        "level",
        "default",
        "scope",
        "evidence_location",
    }

    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)

        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"{path}: missing required columns")

        for r in reader:
            repo_id = r["id"].strip()
            category = r["category"].strip()
            key = (repo_id, category)

            if key in rows:
                raise ValueError(f"{path}: duplicate row {key}")

            if repo_id not in sample:
                raise ValueError(f"{path}: unknown repository {repo_id}")

            if category not in CATEGORIES:
                raise ValueError(f"{path}: invalid category {category}")

            if (
                r["repository"].strip(),
                r["commit"].strip(),
            ) != sample[repo_id]:
                raise ValueError(f"{path}: sample mismatch {key}")

            level = r["level"].strip()
            default = r["default"].strip().lower()
            scope = r["scope"].strip().lower()

            if level not in LEVELS:
                raise ValueError(f"{path}: incomplete or invalid level {key}")

            if level == "2":
                if default not in DEFAULTS:
                    raise ValueError(f"{path}: invalid default {key}")

                if scope not in SCOPES:
                    raise ValueError(f"{path}: invalid scope {key}")

            elif default or scope:
                raise ValueError(f"{path}: default and scope require level 2: {key}")

            if level != "0" and not r["evidence_location"].strip():
                raise ValueError(f"{path}: missing evidence {key}")

            rows[key] = (level, default, scope)

    expected = {(repo_id, category) for repo_id in sample for category in CATEGORIES}

    if set(rows) != expected:
        raise ValueError(f"{path}: expected all 300 repository-category pairs")

    return rows


def compare(a, b):
    """Calculate agreement before consensus discussions."""
    if set(a) != set(b):
        raise ValueError("Coding sheets contain different decisions")

    keys = sorted(a)
    results = []

    for category in CATEGORIES:
        selected = [key for key in keys if key[1] == category]

        observed, score = kappa(
            [a[key][0] for key in selected],
            [b[key][0] for key in selected],
        )

        results.append((category, len(selected), observed, score))

    observed, score = kappa(
        [a[key][0] for key in keys],
        [b[key][0] for key in keys],
    )

    results.append(("overall (pooled)", len(keys), observed, score))

    both_level2 = [key for key in keys if a[key][0] == b[key][0] == "2"]

    for attribute, index in (
        ("default activation", 1),
        ("implementation scope", 2),
    ):
        if both_level2:
            observed, score = kappa(
                [a[key][index] for key in both_level2],
                [b[key][index] for key in both_level2],
            )
        else:
            observed, score = None, None

        results.append((attribute, len(both_level2), observed, score))

    return results


def report(results, output=None):
    """Print agreement results and optionally export CSV."""
    lines = [
        (
            "category",
            "decisions",
            "percent_agreement",
            "cohens_kappa",
        )
    ]

    for category, n, observed, score in results:
        lines.append(
            (
                category,
                n,
                "n/a" if observed is None else f"{100 * observed:.1f}",
                "n/a" if score is None else f"{score:.4f}",
            )
        )

    for line in lines:
        print("{:<28} {:>10} {:>20} {:>16}".format(*line))

    if output:
        with Path(output).open("w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerows(lines)


def selftest():
    """Test calculations using synthetic data only."""
    assert kappa(
        ["1", "1", "0", "0"],
        ["1", "1", "0", "0"],
    ) == (1.0, 1.0)

    assert kappa(
        ["0"] * 5,
        ["0"] * 5,
    ) == (1.0, None)

    observed, score = kappa(
        ["1", "1", "0", "0"],
        ["1", "0", "0", "0"],
    )

    assert observed == 0.75
    assert abs(score - 0.5) < 1e-9

    observed, score = kappa(
        ["0", "1"],
        ["1", "0"],
    )

    assert observed == 0
    assert score == -1

    print("PASS: All synthetic agreement tests passed.")
    print("No research agreement values were generated.")


def main():
    if sys.argv[1:] == ["--selftest"]:
        selftest()
        return

    if len(sys.argv) not in (3, 4):
        raise SystemExit(
            "Usage: python3 agreement.py coder_a.csv coder_b.csv [output.csv]"
        )

    try:
        sample = load_sample()
        a = load(sys.argv[1], sample)
        b = load(sys.argv[2], sample)

        output = sys.argv[3] if len(sys.argv) == 4 else None

        report(compare(a, b), output)

    except (ValueError, OSError, KeyError, AttributeError) as exc:
        raise SystemExit(f"ERROR: {exc}") from exc


if __name__ == "__main__":
    main()
