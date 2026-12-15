import json, subprocess, csv, datetime
rows=json.load(open('screening.json'))
Q={"face_swap":8,"lip_sync":7,"portrait_animation":7,"voice_cloning":8}
sample=[]
for mt,k in Q.items():
    el=sorted([r for r in rows if r['decision']=="include:"+mt], key=lambda r:-r['stars'])
    for i,r in enumerate(el[:k]):
        out=subprocess.run(["git","ls-remote","--symref",r['url'],"HEAD"],capture_output=True,text=True,timeout=60).stdout
        br=[l.split()[1].replace("refs/heads/","") for l in out.splitlines() if l.startswith("ref:")]
        sha=[l.split()[0] for l in out.splitlines() if l.endswith("\tHEAD") and not l.startswith("ref:")]
        sample.append(dict(id=f"{mt[:2].upper()}{i+1}",media_type=mt,rank_in_stratum=i+1,eligible_in_stratum=len(el),**{k2:r[k2] for k2 in ['repository','url','stars','created','last_push','archived','license']},default_branch=br[0] if br else "",commit=sha[0] if sha else "ERROR"))
        print(sample[-1]['id'],r['repository'],r['stars'],sample[-1]['commit'][:7],sample[-1]['default_branch'],r['archived'],r['license'])
with open('sample_30.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(sample[0])); w.writeheader(); w.writerows(sample)
json.dump(sample,open('sample_30.json','w'),indent=1)
print("pinned at", datetime.datetime.now(datetime.timezone.utc).isoformat())
