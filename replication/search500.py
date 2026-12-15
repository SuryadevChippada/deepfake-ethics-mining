import json, time, urllib.request, urllib.parse, sys, datetime
QUERIES = {
 "face_swap": ["topic:deepfake","topic:deepfakes","topic:face-swap","topic:faceswap","topic:face-swapping",'"face swap" in:name,description','"deepfake" in:name,description'],
 "lip_sync": ["topic:lip-sync","topic:lipsync","topic:lip-synchronization",'"lip sync" in:name,description','"lipsync" in:name,description'],
 "portrait_animation": ["topic:portrait-animation","topic:talking-head","topic:talking-face","topic:face-reenactment","topic:face-animation",'"portrait animation" in:name,description','"talking head" in:name,description'],
 "voice_cloning": ["topic:voice-cloning","topic:voice-clone","topic:voice-conversion","topic:singing-voice-conversion",'"voice cloning" in:name,description','"voice conversion" in:name,description','"voice clone" in:name,description'],
}
out = {"search_date": datetime.datetime.utcnow().isoformat()+"Z", "queries": []}
for mt, qs in QUERIES.items():
  for q in qs:
    full = q + " stars:500..999"
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode({"q": full, "per_page": 100, "sort":"stars"})
    for attempt in range(3):
      try:
        d = json.load(urllib.request.urlopen(url, timeout=30)); break
      except Exception as e:
        print("retry", q, e, file=sys.stderr); time.sleep(65)
    items = [{k: r[k] for k in ["full_name","html_url","description","stargazers_count","created_at","pushed_at","archived","fork","topics","language"]} | {"license": (r["license"] or {}).get("spdx_id")} for r in d.get("items",[])]
    out["queries"].append({"media_type": mt, "query": full, "total_count": d.get("total_count"), "items": items})
    print(mt, "|", full, "|", d.get("total_count"), file=sys.stderr)
    time.sleep(2.5)
json.dump(out, open("raw_search_500.json","w"), indent=1)
