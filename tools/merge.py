import json, csv, glob, os, sys
# Rebuild data/brands.json and data/models.csv from data/fragments/ (one JSON per brand, models_*.csv).
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
frag = os.path.join(root, "fragments")
order = ["hikvision","dahua","amcrest","lorex","axis","reolink","uniview","hanwha","bosch","vivotek","foscam",
         "tapo","vigi","unifi-protect","ezviz","imou","eufy","wyze","mobotix","milesight","sony","i-pro",
         "avigilon","pelco","grandstream","tenda","xiaomi","xmeye","generic-onvif","sricam","swann","night-owl","zosi"]
brands, errs = {}, []
for p in sorted(glob.glob(os.path.join(frag, "*.json"))):
    slug = os.path.basename(p)[:-5]
    try:
        d = json.load(open(p))
    except Exception as e:
        errs.append(f"{slug}: {e}"); continue
    d["slug"] = slug
    for m in d.get("manuals", []):
        m.pop("local_path", None)   # manuals are linked, not redistributed
    brands[slug] = d
out = [brands[s] for s in order if s in brands] + [brands[s] for s in sorted(brands) if s not in order]
json.dump(out, open(os.path.join(root, "brands.json"), "w"), indent=2, ensure_ascii=False)
rows = []
hdr = ["brand","model","stream","url_pattern","protocol","port","source"]
for p in sorted(glob.glob(os.path.join(frag, "models_*.csv"))):
    with open(p, newline="") as f:
        for r in csv.DictReader(f):
            r = {k.strip(): (v or "").strip() for k, v in r.items() if k}
            if not r.get("url_pattern"): continue
            rows.append({h: r.get(h, "") for h in hdr})
seen, uniq = set(), []
for r in rows:
    k = tuple(r[h] for h in hdr[:4])
    if k in seen: continue
    seen.add(k); uniq.append(r)
uniq.sort(key=lambda r: (r["brand"].lower(), r["model"].lower(), r["stream"]))
with open(os.path.join(root, "models.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=hdr); w.writeheader(); w.writerows(uniq)
print("brands:", len(out), [b["slug"] for b in out])
print("model rows:", len(uniq))
from collections import Counter
print(Counter(r["brand"] for r in uniq))
print("errors:", errs)
