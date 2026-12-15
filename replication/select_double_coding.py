"""Select the 10 non-pilot repositories for independent double coding.

Usage: python3 select_double_coding.py [codes_current.csv] [sample_30.csv]

Exhaustive search over all 10-repository subsets of the 24 non-pilot repositories.
Constraint: at least two repositories per media type.
Ranking (lexicographic, higher is better):
  1. number of categories with at least one non-zero first-pass code
  2. number of categories with at least two non-zero codes (so that kappa can vary)
  3. number of repositories with no identified safeguard (agreement on "no evidence" is also tested), capped at 2
  4. lower sum of star ranks within the strata (prefer more visible repositories); ties broken by IDs
The first-pass codes are used only to choose the set; the coding sheets are blank.
"""
import csv, sys, itertools

PILOT = {'FS1', 'FS2', 'LS1', 'PA3', 'VC2', 'VC4'}
C = {r['id']: r for r in csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else 'codes_current.csv'))}
S = {r['id']: r for r in csv.DictReader(open(sys.argv[2] if len(sys.argv) > 2 else 'sample_30.csv'))}
CATS = [c for c in next(iter(C.values())) if c != 'id']
cand = sorted(i for i in C if i not in PILOT)
pos = {i: {c for c in CATS if C[i][c] != '0'} for i in cand}


def score(sel):
    cnt = {c: sum(c in pos[i] for i in sel) for c in CATS}
    return (sum(v >= 1 for v in cnt.values()),
            sum(v >= 2 for v in cnt.values()),
            min(2, sum(not pos[i] for i in sel)),
            -sum(int(S[i]['rank_in_stratum']) for i in sel),
            tuple(-ord(ch) for ch in ''.join(sel)))


best = None
for sel in itertools.combinations(cand, 10):
    if all(sum(i.startswith(m) for i in sel) >= 2 for m in ('FS', 'LS', 'PA', 'VC')):
        s = score(sel)
        if best is None or s > best[0]:
            best = (s, sel)
s, sel = best
print('Selected:', ', '.join(sel))
print(f'Categories with >=1 non-zero code: {s[0]}; with >=2: {s[1]}; repositories without safeguard: {s[2]}')
for c in CATS:
    print(f'  {c:<11} non-zero in {sum(c in pos[i] for i in sel)} of 10: {[i for i in sel if c in pos[i]]}')
