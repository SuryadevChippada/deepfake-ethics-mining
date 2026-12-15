"""Descriptive and exploratory analysis of the coded repositories (all numbers in the paper).

Usage: python3 analysis.py [codes_current.csv] [evidence_current.csv] [sample_30.csv]

Standard library only. The permutation test uses a fixed seed so results are reproducible.
"""
import csv, sys, math, random, collections

codes_f = sys.argv[1] if len(sys.argv) > 1 else 'codes_current.csv'
ev_f = sys.argv[2] if len(sys.argv) > 2 else 'evidence_current.csv'
sample_f = sys.argv[3] if len(sys.argv) > 3 else 'sample_30.csv'

C = {r['id']: r for r in csv.DictReader(open(codes_f))}
CATS = [c for c in next(iter(C.values())) if c != 'id']
S = {r['id']: r for r in csv.DictReader(open(sample_f))}
EV = {(r['id'], r['category']): r for r in csv.DictReader(open(ev_f))}
ids = sorted(C)
n = {i: sum(C[i][c] != '0' for c in CATS) for i in ids}
year = {i: int(S[i]['created'][:4]) for i in ids}

# Licence groups; GitHub NOASSERTION licences classified from the licence text (see paper, Table 2).
LICENCE_TEXT = {'FS4': 'restricting', 'FS6': 'restricting', 'LS5': 'restricting',
                'PA1': 'permissive', 'PA2': 'permissive', 'VC4': 'permissive'}
SPDX = {'MIT': 'permissive', 'Apache-2.0': 'permissive', 'BSD-3-Clause': 'permissive',
        'GPL-3.0': 'copyleft', 'AGPL-3.0': 'copyleft', '': 'none'}
lic = {i: LICENCE_TEXT.get(i, SPDX.get(S[i]['license'])) for i in ids}


def rank(x):
    order = sorted(range(len(x)), key=lambda k: x[k]); r = [0.0] * len(x); i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and x[order[j + 1]] == x[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(x, y):
    rx, ry = rank(x), rank(y); m = (len(x) + 1) / 2
    return sum((a - m) * (b - m) for a, b in zip(rx, ry)) / math.sqrt(
        sum((a - m) ** 2 for a in rx) * sum((b - m) ** 2 for b in ry))


def perm_p(x, y, reps=100_000, seed=1):
    r0 = abs(spearman(x, y)); y = list(y); rnd = random.Random(seed)
    hits = 0
    for _ in range(reps):
        rnd.shuffle(y)
        hits += abs(spearman(x, y)) >= r0 - 1e-12
    return hits / reps


def mean(v):
    return sum(v) / len(v)


pos = [(i, c) for i in ids for c in CATS if C[i][c] != '0']
l2 = [(i, c) for i, c in pos if C[i][c] == '2']
print(f"Repositories: {len(ids)}; with >=1 safeguard: {sum(n[i] > 0 for i in ids)}; without: {[i for i in ids if n[i] == 0]}")
print(f"Non-zero repository-category codes: {len(pos)} of {len(ids) * len(CATS)} ({100 * len(pos) / (len(ids) * len(CATS)):.0f}%)")
print(f"Level 1: {len(pos) - len(l2)}; level 2: {len(l2)}")
dflt = collections.Counter(EV[k]['default'] for k in l2)
scope = collections.Counter(EV[k]['scope'] for k in l2)

print(f"Level-2 defaults: {dict(dflt)}")
print(f"Level-2 scopes: {dict(scope)}")

for k in l2:
    print(f"  {k}: {EV[k]['default']} / {EV[k]['scope']}")

print('\nPer category (repos >=1 / repos =2):')
for c in CATS:
    print(f"  {c:<11} {sum(C[i][c] != '0' for i in ids):>2} / {sum(C[i][c] == '2' for i in ids)}")
print('\nMean categories per media type:')
for mt in ['FS', 'LS', 'PA', 'VC']:
    v = [n[i] for i in ids if i.startswith(mt)]
    print(f"  {mt}: n={len(v)} mean={mean(v):.2f} range={min(v)}-{max(v)}")

print('\nExploratory: creation year')
grp = lambda y: 'up to 2020' if y <= 2020 else ('2021-2023' if y <= 2023 else '2024 or later')
for g in ['up to 2020', '2021-2023', '2024 or later']:
    v = [i for i in ids if grp(year[i]) == g]
    print(f"  {g}: n={len(v)} mean={mean([n[i] for i in v]):.2f} media={dict(collections.Counter(i[:2] for i in v))}")
for label, sub in [('all', ids), ('without VC1, VC3', [i for i in ids if i not in ('VC1', 'VC3')])]:
    x, y = [year[i] for i in sub], [n[i] for i in sub]
    print(f"  Spearman ({label}, n={len(sub)}): rho={spearman(x, y):.3f}, permutation p={perm_p(x, y):.3f}")

print('\nExploratory: licence type (mean categories; without licence category; level-2 codes)')
for g in ['copyleft', 'restricting', 'permissive', 'none']:
    v = [i for i in ids if lic[i] == g]
    print(f"  {g:<11} n={len(v):>2} mean={mean([n[i] for i in v]):.2f} "
          f"excl_licence={mean([n[i] - (C[i]['licence'] != '0') for i in v]):.2f} "
          f"level2={sum(C[i][c] == '2' for i in v for c in CATS)}  {v}")
