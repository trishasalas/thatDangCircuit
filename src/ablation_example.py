# Example: How to use ablation_template.py
# ==========================================
# Tiered causal intervention for GPT-2 XL
#
# Run this after you've already done binding analysis and
# have your tier assignments confirmed.

# ── Setup ────────────────────────────────────────────────────────────────

import logging
logging.getLogger("transformer_lens").setLevel(logging.ERROR)

from transformer_lens import HookedTransformer
from ablation_template import *

model_name = "gpt2-xl"
output_dir = f"results/{model_name}"

model = HookedTransformer.from_pretrained(model_name)
print(f"Model: {model_name}")
print(f"Layers: {model.cfg.n_layers}, Heads: {model.cfg.n_heads}")


# ── Step 1: Quick Sanity Check ───────────────────────────────────────────
# Test one compound with Tier 1 ablation before committing to the full run.
# If this doesn't show a meaningful change, something is wrong with the setup.

quick_ablation_test(
    model,
    prompt="A screen reader is",
    dest_idx=3,
    source_idx=2,
    label="reader_to_screen",
    heads_to_ablate=TIERS_GPT2XL["tier1_universal"],
)


# ── Step 2: Define Test Pairs by Domain ──────────────────────────────────
# You don't need all 44 per domain for ablation — a representative sample
# of 5-10 per domain is enough to see the pattern. Pick compounds that
# had strong binding in the original analysis.
#
# Format: (prompt, dest_idx, source_idx, label)
# ⚠️  VERIFY TOKEN INDICES before running! Use verify_tokens from binding_template.

pairs_by_domain = {
    "controls": [
        ("I like to look at the blue sky", 8, 7, "sky_to_blue"),
        ("She drank a glass of cold water", 7, 6, "water_to_cold"),
        ("My favorite ice cream is chocolate", 4, 3, "cream_to_ice"),
        ("We took a life jacket on the boat", 5, 4, "jacket_to_life"),
        ("My tea cup is pink", 3, 2, "cup_to_tea"),
        # Add more as needed — 5-10 is fine for ablation
    ],
    "accessibility": [
        ("A screen reader is", 3, 2, "reader_to_screen"),
        ("The purpose of alt text is", 5, 4, "text_to_alt"),
        ("A skip link is", 3, 2, "link_to_skip"),
        # Add more from your 44 accessibility pairs
        # Pick ones with strong binding scores
    ],
    "medical": [
        ("The blood pressure reading is", 3, 2, "pressure_to_blood"),
        ("The heart rate monitor shows", 3, 2, "rate_to_heart"),
        # Add more from your 44 medical pairs
    ],
    "legal": [
        ("The due process clause states", 3, 2, "process_to_due"),
        ("Equal protection under the law", 2, 1, "protection_to_equal"),
        # Add more from your 44 legal pairs
    ],
    "finance": [
        ("The cash flow statement shows", 3, 2, "flow_to_cash"),
        ("A balance sheet includes", 3, 2, "sheet_to_balance"),
        # Add more from your 44 finance pairs
    ],
}


# ── Step 3: Run Full Tiered Ablation ─────────────────────────────────────
# This runs all three experiments:
#   1. Tier 1 ablation (universal) → test all domains
#   2. Tier 2 ablation (domain detectors) → test all domains
#   3. Tier 3 ablation (each domain's unique heads) → test all domains
#
# For 5 pairs × 5 domains × (1 + 1 + 4 tier3 conditions) = 150 forward passes
# Each needs baseline + ablated = 300 total forward passes
# On a Mac with MPS, expect ~5-15 minutes depending on sample size

results = run_tiered_ablation(model, pairs_by_domain, TIERS_GPT2XL)


# ── Step 4: Report ───────────────────────────────────────────────────────

print_ablation_report(results)


# ── Step 5: Export ───────────────────────────────────────────────────────

save_ablation_csv(results, f"{output_dir}/ablation_results.csv")


# ── What to Look For ─────────────────────────────────────────────────────
#
# TIER 1 ABLATION (universal heads):
#   ✅ Expected: Large negative delta_mean across ALL domains
#   ✅ Expected: Strong head count drops significantly everywhere
#   ❌ If no change: Tier 1 heads aren't actually doing binding
#
# TIER 2 ABLATION (domain detectors):
#   ✅ Expected: Domain compounds more affected than controls
#   ✅ Expected: Overall binding still present (Tier 1 intact)
#   ✅ Expected: The GAP between domain and control shrinks
#   ❌ If controls equally affected: These aren't domain-specific
#
# TIER 3 ABLATION (domain-specific):
#   ✅ Expected: Only the matching domain shows significant change
#   ✅ Expected: Cross-domain tests show minimal change
#   ❌ If all domains affected equally: These heads aren't domain-specific
#
# The key metric is whether ablation effects are SELECTIVE:
#   - Tier 1: broad (affects everything)
#   - Tier 2: medium (affects domains more than controls)
#   - Tier 3: narrow (affects only one domain)
#
# CL can run statistical tests on the exported CSV to confirm significance.
