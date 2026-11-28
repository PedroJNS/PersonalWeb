"""Reads public indicators from the Google Scholar profile and writes metrics.json.
If Scholar blocks the request, the old file is kept (the script exits without changes)."""
import json, re, sys, datetime, urllib.request
USER = "fq_AJ10AAAAJ"
URL = f"https://scholar.google.com/citations?user={USER}&hl=en&cstart=0&pagesize=100"
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36", "Accept-Language": "en"})
try:
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
except Exception as e:
    print("fetch failed:", e); sys.exit(0)
vals = re.findall(r'gsc_rsb_std">(\d+)<', html)
if len(vals) < 6:
    print("could not parse profile (probably blocked); keeping previous metrics.json"); sys.exit(0)
data = {
    "citations": int(vals[0]), "h": int(vals[2]), "i10": int(vals[4]),
    "publications": len(re.findall(r'class="gsc_a_tr"', html)),
    "updated": datetime.date.today().isoformat(),
}
json.dump(data, open("metrics.json", "w"), indent=1)
print(data)
