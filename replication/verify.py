import json, subprocess, os, re
s=json.load(open('sample_30.json'))
for r in s:
    d="trees/"+r['repository'].replace('/','__')
    if not os.path.exists(d):
        subprocess.run(["git","clone","-q","--filter=blob:none","--no-checkout","--depth","1","-b",r['default_branch'],r['url'],d],capture_output=True,timeout=170)
    head=subprocess.run(["git","-C",d,"rev-parse","HEAD"],capture_output=True,text=True).stdout.strip()
    files=subprocess.run(["git","-C",d,"ls-tree","-r","--name-only","HEAD"],capture_output=True,text=True).stdout.split("\n")
    top=[f for f in files if "/" not in f]
    readme=[f for f in top if f.lower().startswith("readme")]
    lic=[f for f in top if re.match(r"(licen[cs]e|copying)",f.lower())]
    code=sum(f.endswith(('.py','.cpp','.ts','.js','.rs','.go','.swift','.ipynb')) for f in files)
    ethics=[f for f in files if re.search(r"(ethic|responsib|safety|acceptable.use|disclaimer|usage.polic)",f.lower()) and f.lower().endswith(('.md','.txt','.rst'))]
    r.update(readme_files=readme, licence_files=lic, n_code_files=code, n_files=len(files), ethics_docs=ethics, commit_check=head==r['commit'])
    print(r['id'],r['repository'],"ok" if head==r['commit'] else "SHA MISMATCH "+head[:7],"| README",readme,"| LIC",lic,"| code",code,"| ethics-docs",ethics[:4])
json.dump(s,open('sample_30.json','w'),indent=1)
