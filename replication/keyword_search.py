"""Keyword search over the 30 pinned repositories.

Usage: python3 keyword_search.py <repos_dir> [keywords.tsv] [out_dir]

<repos_dir> contains one folder per sample ID (FS1 ... VC8), as created by
clone_pinned.sh. The search terms come only from keywords.tsv (the single
authoritative list). Matches only locate candidate evidence; codes are assigned
after reading the matching files and the complete README.

Outputs (in out_dir, default: current directory):
  keyword_hits.csv          one row per matching line (id, category, lang, pattern, file, line, text)
  keyword_hits_summary.csv  per repository and category: matching lines and files
"""
import csv, os, re, sys, collections

SKIP_DIRS = {'.git', 'node_modules', 'third_party', 'vendor', 'site-packages', 'venv', '.venv',
             'dist', 'build', '__pycache__'}
SKIP_FILES = {'package-lock.json', 'yarn.lock', 'pnpm-lock.yaml', 'bun.lock', 'Cargo.lock', 'poetry.lock', 'uv.lock'}
TEXT_EXT = {'.py', '.js', '.ts', '.tsx', '.jsx', '.md', '.rst', '.txt', '.yaml', '.yml', '.json', '.toml',
            '.ini', '.cfg', '.sh', '.bat', '.ipynb', '.html', '.vue', '.rs', '.swift', '.kt', ''}
DOC_EXT = {'.md', '.txt', '.rst', ''}
LICENCE_PREFIX = ('LICENSE', 'LICENCE', 'COPYING', 'NOTICE')
MAX_BYTES = 2_000_000


def load_keywords(path):
    content, filename = [], []
    for row in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
        pat = re.compile(row['pattern'], re.I)
        (filename if row['lang'] == 'file' else content).append((row['category'], row['lang'], row['pattern'], pat))
    return content, filename


def is_text(name):
    return os.path.splitext(name)[1].lower() in TEXT_EXT or name.upper().startswith(LICENCE_PREFIX)


def search(repo_dir, rid, content, filename):
    hits = []
    for root, dirs, files in os.walk(repo_dir):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            p = os.path.join(root, f)
            rel = os.path.relpath(p, repo_dir)
            if f in SKIP_FILES or f.endswith('.min.js') or not is_text(f):
                continue
            if os.path.splitext(f)[1].lower() in DOC_EXT:
                for cat, lang, raw, pat in filename:
                    if pat.search(f):
                        hits.append((rid, cat, lang, raw, rel, 0, '(file name)'))
            try:
                if os.path.getsize(p) > MAX_BYTES:
                    continue
                lines = open(p, encoding='utf-8', errors='ignore').read().split('\n')
            except OSError:
                continue
            for i, line in enumerate(lines, 1):
                for cat, lang, raw, pat in content:
                    if pat.search(line):
                        hits.append((rid, cat, lang, raw, rel, i, line.strip()[:200]))
    return hits


def main():
    repos = sys.argv[1]
    kw = sys.argv[2] if len(sys.argv) > 2 else 'keywords.tsv'
    out = sys.argv[3] if len(sys.argv) > 3 else '.'
    content, filename = load_keywords(kw)
    ids = sorted(d for d in os.listdir(repos) if os.path.isdir(os.path.join(repos, d)))
    rows = []
    for rid in ids:
        rows += search(os.path.join(repos, rid), rid, content, filename)
    with open(os.path.join(out, 'keyword_hits.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['id', 'category', 'lang', 'pattern', 'file', 'line', 'text'])
        w.writerows(rows)
    lines, files = collections.Counter(), collections.defaultdict(set)
    for rid, cat, _, _, rel, _, _ in rows:
        lines[rid, cat] += 1
        files[rid, cat].add(rel)
    cats = list(dict.fromkeys(c for c, *_ in content + filename))
    with open(os.path.join(out, 'keyword_hits_summary.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['id', 'category', 'matching_lines', 'matching_files'])
        for rid in ids:
            for c in cats:
                w.writerow([rid, c, lines[rid, c], len(files[rid, c])])
    print(f'{len(ids)} repositories, {len(rows)} matching lines')


if __name__ == '__main__':
    main()
