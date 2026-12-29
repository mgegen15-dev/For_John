#!/usr/bin/env python3
"""Engine cycle 17: before and after the FDA's 2019 adolescent guidance, across trials of every status.

Pre-registered in research_notes/Engine/cycle-17-fda-guidance-all-trials/PREREGISTRATION.md (commit c2841de).

  python3 tools/engine_cycle17_fda_all_trials.py fetch   # ClinicalTrials.gov; raw to data/engine/cycle17/raw/ (not in git)
  python3 tools/engine_cycle17_fda_all_trials.py         # counts
  python3 tools/engine_cycle17_fda_all_trials.py added   # only the counts added on December 29, 2026, from trials.csv (no raw records needed)

The counts under "added_2026_12_29" in results.json were not in the pre-registration. They were added after an independent
check (research_notes/Audit/audit_AA_cycle_17_recheck_2026-12-29.md) to show what the worldwide fall is made of.

Outputs: data/engine/cycle17/trials.csv, results.json, by_year.csv, docs/figures/engine17_years.svg
"""
import csv
import json
import math
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine_cycle12_teen_access as c12     # noqa: E402
import engine_cycle16_fda_guidance as c16    # noqa: E402

ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "data", "engine", "cycle17", "raw")
OUT = os.path.join(ROOT, "data", "engine", "cycle17")
FIG = os.path.join(ROOT, "docs", "figures")
PERIODS = {"before": ("2014-01-01", "2018-12-31"), "after": ("2020-01-01", "2024-12-31")}


def fetch():
    os.makedirs(RAW, exist_ok=True)
    for key, (a, b) in PERIODS.items():
        studies, token = [], None
        while True:
            q = {"query.cond": "solid tumor", "filter.advanced": f"AREA[StudyType]INTERVENTIONAL AND AREA[StartDate]RANGE[{a},{b}]",
                 "pageSize": "1000", "format": "json"}
            if token:
                q["pageToken"] = token
            d = json.load(urllib.request.urlopen("https://clinicaltrials.gov/api/v2/studies?" + urllib.parse.urlencode(q), timeout=180))
            studies += d.get("studies", [])
            token = d.get("nextPageToken")
            if not token:
                break
            time.sleep(0.3)
        json.dump({"searched": time.strftime("%Y-%m-%d"), "period": [a, b], "studies": studies}, open(os.path.join(RAW, f"{key}.json"), "w"))
        print(key, len(studies))


def mantel_haenszel(rows, *keys):
    """Odds ratio for accepting teenagers, after against before, pooled over strata of the given columns, with a 95% interval
    (Mantel-Haenszel; Robins-Breslow-Greenland variance)."""
    strata = {}
    for r in rows:
        t = strata.setdefault(tuple(r[k] for k in keys), [0, 0, 0, 0])   # after yes, after no, before yes, before no
        t[(0 if r["period"] == "after" else 2) + (not r["accepts_teenagers"])] += 1
    R = S = PR = PSQR = QS = 0.0
    for a, b, c, d in strata.values():
        n = a + b + c + d
        p, q, x, y = (a + d) / n, (b + c) / n, a * d / n, b * c / n
        R, S, PR, PSQR, QS = R + x, S + y, PR + p * x, PSQR + p * y + q * x, QS + q * y
    se = math.sqrt(PR / (2 * R * R) + PSQR / (2 * R * S) + QS / (2 * S * S))
    o = R / S
    return {"odds_ratio": o, "lo": math.exp(math.log(o) - 1.96 * se), "hi": math.exp(math.log(o) + 1.96 * se), "strata": len(strata)}


def share_if_only_mix_changed(rows, *keys):
    """The share the later trials would have if each kind of trial (by the given columns) had kept its 2014-2018 share accepting teenagers."""
    before, after = {}, {}
    for r in rows:
        t = (before if r["period"] == "before" else after).setdefault(tuple(r[k] for k in keys), [0, 0])
        t[0] += r["accepts_teenagers"]
        t[1] += 1
    return sum(before[k][0] / before[k][1] * n for k, (_, n) in after.items()) / sum(n for _, n in after.values())


def added(rows):
    """Counts that were not in the pre-registration, added December 29, 2026 after an independent check. They use only trials.csv columns."""
    def mix(f):
        out = {}
        for key in PERIODS:
            g = [r for r in rows if r["period"] == key]
            k = sum(1 for r in g if f(r))
            out[key] = {"k": k, "n": len(g), "share": k / len(g)}
        return out

    for r in rows:
        r["stated_min_12"] = r["min_years"] is not None and r["min_years"] >= 12
    us = [r for r in rows if r["us_site"]]
    adult = [r for r in rows if r["stated_min_12"]]
    return {
        "note": "not in the pre-registration",
        "mix_no_us_site": mix(lambda r: not r["us_site"]),
        "mix_company_led": mix(lambda r: r["sponsor_class"] == "Industry"),
        "mix_min_under_12_or_none_stated": mix(lambda r: r["min_years"] is None or r["min_years"] < 12),
        "mix_no_minimum_stated": mix(lambda r: r["min_years"] is None),
        "us_site": c16.compare(us),
        "no_us_site": c16.compare([r for r in rows if not r["us_site"]]),
        "stated_min_12_or_over": c16.compare(adult),
        "stated_min_12_or_over_industry": c16.compare([r for r in adult if r["sponsor_class"] == "Industry"]),
        "stated_min_12_or_over_us_site": c16.compare([r for r in adult if r["us_site"]]),
        "adjusted_sponsor_and_us_site": mantel_haenszel(rows, "sponsor_class", "us_site"),
        "adjusted_stated_min_12_and_us_site": mantel_haenszel(rows, "stated_min_12", "us_site"),
        "min_under_12_or_none_stated_accepting": {"k": sum(1 for r in rows if not r["stated_min_12"] and r["accepts_teenagers"]),
                                                  "n": sum(1 for r in rows if not r["stated_min_12"])},
        "no_minimum_stated_max_30_or_under": {"k": sum(1 for r in rows if r["min_years"] is None and (c12.age_years(r["max_age"]) or 999) <= 30),
                                              "n": sum(1 for r in rows if r["min_years"] is None)},
        "after_share_if_only_mix_changed": {
            "stated_min_12_or_over": share_if_only_mix_changed(rows, "stated_min_12"),
            "us_site": share_if_only_mix_changed(rows, "us_site"),
            "both": share_if_only_mix_changed(rows, "stated_min_12", "us_site"),
        },
    }


def add_only():
    """Recompute the added counts from the committed trials.csv and store them in results.json, leaving the rest of it unchanged."""
    rows = list(csv.DictReader(open(os.path.join(OUT, "trials.csv"), newline="")))
    for r in rows:
        r["year"], r["min_years"] = int(r["year"]), c12.age_years(r["min_age"])
        r["accepts_teenagers"], r["us_site"] = r["accepts_teenagers"] == "True", r["us_site"] == "True"
    path = os.path.join(OUT, "results.json")
    S = json.load(open(path))
    assert c16.compare(rows) == S["H1"], "trials.csv does not reproduce the main result"
    S["added_2026_12_29"] = added(rows)
    json.dump(S, open(path, "w"), indent=1)
    print(json.dumps(S["added_2026_12_29"], indent=1))


def main():
    os.makedirs(OUT, exist_ok=True)
    rows, raw_n, withdrawn = [], {}, 0
    for key in PERIODS:
        d = json.load(open(os.path.join(RAW, f"{key}.json")))
        raw_n[key] = len(d["studies"])
        for s in d["studies"]:
            if s["protocolSection"]["statusModule"].get("overallStatus") == "WITHDRAWN":
                withdrawn += 1
                continue
            r = c12.record(s)
            if not (r["solid_condition"] and c12.DRUG_TYPES & set(r["intervention_types"]) and r["phases"] & c12.EARLY):
                continue
            sd = s["protocolSection"]["statusModule"].get("startDateStruct", {}).get("date", "")
            r["year"] = int(sd[:4])
            r["period"] = key
            rows.append(r)
    S = {"preregistration_commit": "c2841de", "raw_records": raw_n, "withdrawn_excluded": withdrawn, "trials": len(rows)}
    S["H1"] = c16.compare(rows)
    S["verdict_H1"] = c16.verdict(S["H1"])
    S["industry"] = c16.compare([r for r in rows if r["sponsor_class"] == "Industry"])
    S["academic_or_other"] = c16.compare([r for r in rows if r["sponsor_class"] != "Industry"])
    S["adult_type"] = c16.compare([r for r in rows if r["min_years"] is None or r["min_years"] >= 12])
    S["adult_type_industry"] = c16.compare([r for r in rows if (r["min_years"] is None or r["min_years"] >= 12) and r["sponsor_class"] == "Industry"])
    S["P47"] = "right" if S["verdict_H1"] == "Supported" else "wrong"
    S["P48"] = "right" if S["industry"]["after"]["share"] < 0.05 else "wrong"
    by = {}
    for r in rows:
        b = by.setdefault(r["year"], {"teen": 0, "n": 0, "teen_industry": 0, "n_industry": 0})
        b["teen"] += r["accepts_teenagers"]
        b["n"] += 1
        if r["sponsor_class"] == "Industry":
            b["teen_industry"] += r["accepts_teenagers"]
            b["n_industry"] += 1
    for v in by.values():
        v["share"] = v["teen"] / v["n"]
    S["by_year"] = {str(k): v for k, v in sorted(by.items())}
    S["added_2026_12_29"] = added(rows)
    json.dump(S, open(os.path.join(OUT, "results.json"), "w"), indent=1)
    cols = ["nct", "title", "status", "phase", "year", "period", "min_age", "max_age", "accepts_teenagers", "sponsor_class", "us_site"]
    c12.write(sorted(rows, key=lambda r: r["nct"]), os.path.join(OUT, "trials.csv"), cols)
    with open(os.path.join(OUT, "by_year.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["start_year", "trials", "accept_teenagers", "share", "company_led", "company_led_accepting"])
        for y, v in sorted(by.items()):
            w.writerow([y, v["n"], v["teen"], f'{v["share"]:.3f}', v["n_industry"], v["teen_industry"]])
    c16.bars(by, os.path.join(FIG, "engine17_years.svg"),
             subtitle="Early-phase &quot;solid tumour&quot; drug trials of every status, by start year (2019 left out). Dashed line: FDA guidance, March 2019.",
             guidance_after_year=2018)
    print(json.dumps({k: v for k, v in S.items() if k != "by_year"}, indent=1))
    print("by year:", {k: (v["teen"], v["n"]) for k, v in S["by_year"].items()})


if __name__ == "__main__":
    {"fetch": fetch, "added": add_only}.get(" ".join(sys.argv[1:]), main)()
