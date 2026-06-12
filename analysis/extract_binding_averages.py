"""
Extract per-head average binding from control_binding.xlsx
for the blog visualization.
"""
import openpyxl
from collections import defaultdict
import csv

WORKBOOK = "/Users/trishasalas/Repos/Research/thatDangCircuit/analysis/control_binding.xlsx"

# Binding data sheets for GPT-2 XL (all domains + controls)
SHEETS = [
    "all_domain_binding",      # accessibility
    "all_control_binding",     # controls
    "all_medical_binding",     # medical
    "all_finance_binding",     # finance
    "all_legal_binding",       # legal
]

DOMAIN_MAP = {
    "all_domain_binding": "accessibility",
    "all_control_binding": "control",
    "all_medical_binding": "medical",
    "all_finance_binding": "finance",
    "all_legal_binding": "legal",
}

wb = openpyxl.load_workbook(WORKBOOK, data_only=True)

# Collect all scores per (layer, head) per domain
head_scores = defaultdict(lambda: defaultdict(list))  # (layer, head) -> domain -> [scores]
head_scores_all = defaultdict(list)  # (layer, head) -> [all scores]

for sheet_name in SHEETS:
    ws = wb[sheet_name]
    domain = DOMAIN_MAP[sheet_name]
    
    for row in ws.iter_rows(min_row=2, values_only=True):  # skip header
        compound, layer, head, score = row[:4]
        if layer is not None and head is not None and score is not None:
            key = (int(layer), int(head))
            head_scores[key][domain].append(float(score))
            head_scores_all[key].append(float(score))

# Calculate per-head averages
results = []
for (layer, head), scores in head_scores_all.items():
    avg = sum(scores) / len(scores)
    
    # Per-domain averages
    domain_avgs = {}
    for domain in DOMAIN_MAP.values():
        d_scores = head_scores[(layer, head)].get(domain, [])
        domain_avgs[domain] = sum(d_scores) / len(d_scores) if d_scores else 0
    
    # Check if "universal" (high average across ALL domains)
    min_domain_avg = min(domain_avgs.values()) if domain_avgs else 0
    
    results.append({
        "layer": layer,
        "head": head,
        "avg_all": round(avg, 4),
        "min_domain_avg": round(min_domain_avg, 4),
        "n_observations": len(scores),
        **{f"avg_{d}": round(v, 4) for d, v in domain_avgs.items()},
    })

# Sort by overall average, descending
results.sort(key=lambda x: x["avg_all"], reverse=True)

# Print top 20
print("TOP 20 HEADS BY AVERAGE BINDING (GPT-2 XL, all domains)")
print(f"{'Layer':>5} {'Head':>5} {'Avg':>7} {'Min':>7} {'Acc':>7} {'Med':>7} {'Leg':>7} {'Fin':>7} {'Ctrl':>7} {'N':>5}")
print("-" * 70)
for r in results[:20]:
    print(f"{r['layer']:>5} {r['head']:>5} {r['avg_all']:>7.4f} {r['min_domain_avg']:>7.4f} "
          f"{r.get('avg_accessibility', 0):>7.4f} {r.get('avg_medical', 0):>7.4f} "
          f"{r.get('avg_legal', 0):>7.4f} {r.get('avg_finance', 0):>7.4f} "
          f"{r.get('avg_control', 0):>7.4f} {r['n_observations']:>5}")

# Also print the known universal heads specifically
print("\n\nKNOWN UNIVERSAL HEADS:")
universal = [(9,7), (11,2), (12,21), (13,20), (14,12), (15,19)]
for layer, head in universal:
    r = next((x for x in results if x["layer"] == layer and x["head"] == head), None)
    if r:
        print(f"  L{layer}-H{head}: avg={r['avg_all']:.4f} min_domain={r['min_domain_avg']:.4f} "
              f"acc={r.get('avg_accessibility',0):.4f} med={r.get('avg_medical',0):.4f} "
              f"leg={r.get('avg_legal',0):.4f} fin={r.get('avg_finance',0):.4f} "
              f"ctrl={r.get('avg_control',0):.4f}")
    else:
        print(f"  L{layer}-H{head}: NOT FOUND")

# Save full results as CSV
outpath = "/Users/trishasalas/Repos/Research/thatDangCircuit/analysis/head_binding_averages.csv"
fields = ["layer", "head", "avg_all", "min_domain_avg", "n_observations",
          "avg_accessibility", "avg_medical", "avg_legal", "avg_finance", "avg_control"]
with open(outpath, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    for r in results:
        writer.writerow({k: r.get(k, 0) for k in fields})

print(f"\nFull results saved to {outpath}")
