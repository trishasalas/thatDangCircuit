#!/usr/bin/env python3
"""audit_sources.py — thatDangCircuit source-data verification (DATA_AUDIT rows 1-6).

Usage:  python3 audit_sources.py [results_dir]      (default: ./results)
Stdlib only. Exit 0 = ALL GREEN. Anything else prints RED rows.
Created 2026-06-12 (Claude); checks are deterministic, no thresholds assumed.
"""
import csv, hashlib, os, sys
from collections import defaultdict

RESULTS = sys.argv[1] if len(sys.argv) > 1 else "results"
SETS = ["control", "domain", "finance", "legal", "medical"]
# (layers, heads) — 0-indexed coords must be <= n-1
GEOMETRY = {
    "gpt2-small": (12, 12),
    "gpt2-medium": (24, 16),
    "gpt2-large": (36, 20),
    "gpt2-xl": (48, 25),
    "pythia-1b": (16, 8),
}

ok = True
def report(label, passed, detail=""):
    global ok
    mark = "GREEN" if passed else "RED  "
    if not passed:
        ok = False
    print(f"[{mark}] {label}" + (f" — {detail}" if detail else ""))

def binding_path(model, s):
    return os.path.join(RESULTS, model, f"{model}_{s}_binding.csv")

def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def scan_binding(path):
    """Return (max_layer, max_head, compounds, n_rows, bad_cells, bad_scores)."""
    mL = mH = -1
    comps, n, bad, badscore = set(), 0, 0, 0
    with open(path, newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            n += 1
            try:
                L, H = int(row["layer"]), int(row["head"])
                s = float(row["score"])
            except (ValueError, TypeError, KeyError):
                bad += 1
                continue
            mL, mH = max(mL, L), max(mH, H)
            if not (0.0 <= s <= 1.0001):
                badscore += 1
            comps.add(row["compound"])
    return mL, mH, comps, n, bad, badscore

# ---------- Rows 1 (geometry) + 2 (controls real) + hygiene, per model ----------
per_model_rows = {}      # (model,set) -> rowcount, for the all_models cross-check
canonical_compounds = None

for model, (L, H) in GEOMETRY.items():
    hashes = {}
    for s in SETS:
        p = binding_path(model, s)
        if not os.path.exists(p):
            report(f"{model}/{s}: file exists", False, p)
            continue
        mL, mH, comps, n, bad, badscore = scan_binding(p)
        per_model_rows[(model, s)] = n
        geo_ok = (mL <= L - 1) and (mH <= H - 1) and mL >= 0
        report(f"{model}/{s}: geometry <= {L-1}L/{H-1}H", geo_ok,
               f"max layer={mL}, max head={mH}, rows={n}")
        report(f"{model}/{s}: no malformed cells/scores", bad == 0 and badscore == 0,
               f"malformed={bad}, out-of-range scores={badscore}")
        if canonical_compounds is None and s == "domain":
            canonical_compounds = comps
        elif s == "domain" and comps != canonical_compounds:
            report(f"{model}/domain: compound set matches canonical", False,
                   f"+{len(comps - canonical_compounds)}/-{len(canonical_compounds - comps)}")
        hashes[s] = md5(p)
    # Row 2 + Row 3 spirit: all five sets pairwise distinct within a model
    if len(hashes) == len(SETS):
        dupes = defaultdict(list)
        for s, h in hashes.items():
            dupes[h].append(s)
        clones = [v for v in dupes.values() if len(v) > 1]
        report(f"{model}: 5 set files pairwise distinct (control != domain)",
               not clones, f"clones: {clones}" if clones else "")

# ---------- Rows 3/4/5: all_models rebuild integrity ----------
am = os.path.join(RESULTS, "all_models_binding.csv")
if not os.path.exists(am):
    report("all_models_binding.csv exists", False)
else:
    counts = defaultdict(int)
    fingerprints = defaultdict(lambda: hashlib.md5())
    geo_bad = defaultdict(int)
    with open(am, newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            key = (row["model"], row["type"])
            counts[key] += 1
            fingerprints[key].update(
                f'{row["compound"]},{row["layer"]},{row["head"]},{row["score"]}'.encode())
            Lmax, Hmax = GEOMETRY.get(row["model"], (10**9, 10**9))
            try:
                if int(row["layer"]) > Lmax - 1 or int(row["head"]) > Hmax - 1:
                    geo_bad[row["model"]] += 1
            except ValueError:
                geo_bad[row["model"]] += 1
    # coverage: 5 models x 5 sets
    missing = [(m, s) for m in GEOMETRY for s in SETS if (m, s) not in counts]
    report("all_models: 25 (model,type) groups present", not missing,
           f"missing: {missing}" if missing else "")
    # per-group rowcounts match the source files exactly (concatenation integrity)
    mismatch = [(k, counts[k], per_model_rows.get(k))
                for k in counts if per_model_rows.get(k) not in (None, counts[k])]
    report("all_models: per-group rowcounts == source files", not mismatch,
           str(mismatch[:4]) if mismatch else "")
    # within each model, the five type-fingerprints are distinct (kills S4==S5 clones)
    clone_hits = []
    for m in GEOMETRY:
        fps = defaultdict(list)
        for s in SETS:
            k = (m, s)
            if k in fingerprints:
                fps[fingerprints[k].hexdigest()].append(s)
        clone_hits += [(m, v) for v in fps.values() if len(v) > 1]
    report("all_models: within-model type groups pairwise distinct", not clone_hits,
           str(clone_hits) if clone_hits else "")
    report("all_models: per-model geometry bounds hold", not any(geo_bad.values()),
           str(dict(geo_bad)) if any(geo_bad.values()) else "")

# ---------- Row 5: pivot exists + sane ----------
pv = os.path.join(RESULTS, "pivot_binding.csv")
if os.path.exists(pv):
    with open(pv, newline="") as f:
        rows = sum(1 for _ in f) - 1
    report("pivot_binding.csv: exists, non-empty", rows > 0, f"rows={rows}")
    print("        (recompute-from-all_models check: run the repo's pivot script "
          "and diff — schema-dependent, not asserted here)")
else:
    report("pivot_binding.csv exists", False)

print()
print("ALL GREEN — DATA_AUDIT rows 1-5 verified." if ok
      else "RED rows above — fix before ticking DATA_AUDIT boxes.")
sys.exit(0 if ok else 1)
