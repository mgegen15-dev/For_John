#!/usr/bin/env python3
"""Trial-status watch: catch public pages that describe a trial whose registry status has since changed.

Every ClinicalTrials.gov ID (NCT########) named in a public file (the list in tools/check_site.py) is looked up
live through the ClinicalTrials.gov API v2. Its overall status is compared with the snapshot in
data/trial_status_snapshot.csv, the statuses as of the last time the pages naming each trial were reviewed.
Only the overall status is compared: changes to ages, sites or titles are not detected (the registry's
last-update date is printed so a reviewer can see when a record last changed).

  python3 tools/check_trials.py            # report trials whose status changed since the snapshot, and the pages naming them
  python3 tools/check_trials.py --update   # ONLY after every CHANGED or NEW trial's pages have been reviewed and fixed:
                                           # record today's live statuses as the new snapshot

Exit codes: 0 nothing to review; 1 a status changed, a trial is new to the snapshot, or a trial was not found
(the weekly audit flags these); 2 the registry could not be reached or the arguments were wrong.
Trial IDs inside docs/data/explorer.json are not scanned: the explorer shows no trial status.
A change does not mean a page is wrong; it means the pages listed must be re-read for that trial.
A status recorded in the snapshot is only a baseline: it says nothing about whether the pages were right on that day.
"""
import csv
import datetime
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_site as cs  # noqa: E402  (public-file list)

ROOT = os.path.dirname(HERE)
SNAPSHOT = os.path.join(ROOT, "data", "trial_status_snapshot.csv")
API = "https://clinicaltrials.gov/api/v2/studies"


def named_trials():
    ids = {}
    for f in cs.public_files():
        for n in set(re.findall(r"\bNCT\d{8}\b", open(os.path.join(ROOT, f), encoding="utf-8").read())):
            ids.setdefault(n, []).append(f)
    return ids


def live(ids):
    out, ids = {}, sorted(ids)
    for i in range(0, len(ids), 50):
        q = urllib.parse.urlencode({"filter.ids": ",".join(ids[i:i + 50]), "pageSize": 50,
                                    "fields": "NCTId,OverallStatus,LastUpdatePostDate"})
        for attempt in range(4):
            try:
                with urllib.request.urlopen(f"{API}?{q}", timeout=60) as r:
                    data = json.load(r)
                break
            except Exception:
                if attempt == 3:
                    raise
                time.sleep(2 ** attempt)
        for s in data.get("studies", []):
            p = s["protocolSection"]
            out[p["identificationModule"]["nctId"]] = (p["statusModule"].get("overallStatus", ""),
                                                       p["statusModule"].get("lastUpdatePostDateStruct", {}).get("date", ""))
    return out


def main():
    args = sys.argv[1:]
    if any(a != "--update" for a in args):
        print(f"unknown argument(s): {[a for a in args if a != '--update']}", file=sys.stderr)
        return 2
    update = "--update" in args
    named = named_trials()
    try:
        now = live(named)
    except Exception as e:
        print(f"registry not reachable: {e}", file=sys.stderr)
        return 2
    snap = {r["nct"]: r for r in csv.DictReader(open(SNAPSHOT, encoding="utf-8"))} if os.path.exists(SNAPSHOT) else {}
    changed, new, missing = [], [], [n for n in named if n not in now]
    for n in sorted(named):
        if n not in now:
            continue
        if n not in snap:
            new.append(n)
        elif snap[n]["status"] != now[n][0]:
            changed.append(n)
    print(f"{len(named)} trials named in public files; {len(now)} found in the registry")
    for n in changed:
        print(f"CHANGED  {n}: {snap[n]['status']} -> {now[n][0]} (registry update {now[n][1]}); named in: {'; '.join(sorted(named[n]))}")
    for n in new:
        print(f"NEW      {n}: {now[n][0]} (registry update {now[n][1]}); named in: {'; '.join(sorted(named[n]))}")
    for n in missing:
        print(f"MISSING  {n}: not returned by the registry; named in: {'; '.join(sorted(named[n]))}")
    if update:
        if missing:
            print("not updating: some named trials were not found in the registry; fix those pages first", file=sys.stderr)
            return 1
        today = datetime.date.today().isoformat()
        with open(SNAPSHOT, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["nct", "status", "registry_last_update", "snapshot_date"])
            for n in sorted(now):
                w.writerow([n, now[n][0], now[n][1], today])
        print(f"snapshot written: {len(now)} trials, {today}")
        return 0
    return 1 if (changed or new or missing) else 0


if __name__ == "__main__":
    sys.exit(main())
