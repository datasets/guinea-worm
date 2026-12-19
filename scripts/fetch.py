"""Download reported Guinea worm cases (WHO, via Our World in Data) into archive/.
    python3 scripts/fetch.py        (standard library only)

WHO publishes country counts of dracunculiasis cases in its yearly global surveillance summaries
(Weekly Epidemiological Record); the GHO API serves no values for them, so this uses Our World in
Data's compiled series of the WHO figures (CSV plus its metadata JSON). Writes archive/ (as
downloaded) and archive/sources.json (URLs, bytes, sha256, date). Requests carry an identified
User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
BASE = "https://ourworldindata.org/grapher/number-of-reported-guinea-worm-dracunculiasis-cases"
Q = "?v=1&csvType=full&useColumnShortNames=true"
FILES = {"guinea-worm-cases.csv": BASE + ".csv" + Q, "guinea-worm-cases.metadata.json": BASE + ".metadata.json" + Q}

files = []
for name, url in FILES.items():
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                body = r.read()
            break
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)
    (ARCHIVE / name).write_bytes(body)
    files.append({"name": name, "url": url, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    print(f"{url}: {len(body)} bytes")
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
