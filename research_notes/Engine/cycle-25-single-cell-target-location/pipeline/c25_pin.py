"""Engine cycle 25: summary and fingerprint of a stage-1 run (outcome-free; reads no count file).

Usage: python3 c25_pin.py <folder with calls_<library>.json> <out folder>

Writes two files into <out folder>:
  stage1_pin.json      for every library, in the order of c25lib.SAMPLES: whether it passes control C1, the reason if
                       it was dropped, the number of reference classes and the number of cells in every compartment.
                       Integers and fixed text only, written in one canonical form, so that a repeat run that gives
                       the same cells gives the same bytes. Its SHA-256 is printed and is what the plan records.
  stage1_summary.json  the same plus the gate values, control values (G, b) and run time of each library.
Both files have one row per library and stay out of git (data/engine/cycle25/raw/). Only the SHA-256 of the pin and
aggregate numbers go into committed text.
"""
import hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c25lib as L

COMPARTMENTS = ["malignant", "fibroblast", "mural", "muscle", "endothelial", "myeloid", "osteoclast", "lymphoid",
                "epithelial", "ambiguous", "unassigned", "excluded"]


def main(calls_dir, out_dir):
    pin, summary = [], []
    for s in L.SAMPLES:
        r = json.load(open(os.path.join(calls_dir, f"calls_{s['sample']}.json")))
        comp = r.get("compartments", {})
        unknown = set(comp) - set(COMPARTMENTS)
        assert not unknown, unknown
        row = dict(library=s["sample"], passes_c1=bool(r["passes"]), dropped=r.get("fail", ""),
                   cells_passing_qc=int(r["cells_qc"]), reference_classes=int(r.get("reference_classes", 0)),
                   cells={c: int(comp.get(c, 0)) for c in COMPARTMENTS})
        pin.append(row)
        summary.append(dict(row, patient=s["patient"], cohort=s["cohort"], lesion=s["lesion"], chemo_before=s["chemo_before"],
                            library_type=s["library"], cells_in_file=r["cells_in_file"], gates=r.get("gates", {}),
                            baseline_groups=r.get("baseline_groups", {}), arm_composite=r.get("arm_composite", {}),
                            purity_b=r.get("purity_b", {}), median_R=r.get("median_R", {}), cnv_genes=r.get("cnv_genes"),
                            seconds=r.get("seconds"), peak_rss_mb=r.get("peak_rss_mb")))
    os.makedirs(out_dir, exist_ok=True)
    blob = (json.dumps(pin, sort_keys=True, separators=(",", ":")) + "\n").encode()
    with open(os.path.join(out_dir, "stage1_pin.json"), "wb") as fh:
        fh.write(blob)
    with open(os.path.join(out_dir, "stage1_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("stage1_pin.json sha256", hashlib.sha256(blob).hexdigest())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
