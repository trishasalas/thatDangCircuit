"""
Tiered Ablation Template
========================
Causal intervention for testing the three-tier compound binding architecture.
Zero-ablates attention heads by tier and measures impact on binding scores.

Hypothesis:
    Tier 1 (universal) ablation → binding collapses for ALL domains
    Tier 2 (domain detector) ablation → domain differentiation lost, binding preserved
    Tier 3 (domain-specific) ablation → only target domain affected

Usage:
    model = HookedTransformer.from_pretrained("gpt2-xl")
    
    results = run_tiered_ablation(model, test_pairs, TIERS_GPT2XL)
    print_ablation_report(results)
    save_ablation_csv(results, "results/gpt2-xl/ablation_results.csv")
"""

import torch
import numpy as np
import csv
import os
from functools import partial


# ── Tier Definitions ──────────────────────────────────────────────────────

# GPT-2 XL tiers (from balanced 218-compound analysis, April 2026)
TIERS_GPT2XL = {
    "tier1_universal": [
        (15, 19), (12, 21), (14, 12), (13, 20), (11, 2), (9, 7),
    ],
    "tier2_domain_detectors": [
        (26, 6), (34, 22),
    ],
    "tier3_accessibility": [
        (4, 10), (0, 12), (13, 8),
    ],
    "tier3_medical": [
        (47, 6), (12, 3), (6, 23),
    ],
    "tier3_legal": [
        (28, 18), (8, 10), (17, 18),
    ],
    "tier3_finance": [
        (8, 5), (10, 16), (39, 18),
    ],
}

# Pythia 2.8B tiers (for future use)
TIERS_PYTHIA28B = {
    "tier1_universal": [
        (1, 12), (1, 6), (1, 11), (4, 16),
    ],
    "tier2_domain_detectors": [
        (21, 15), (6, 6),
    ],
    "tier3_accessibility": [
        (28, 27), (24, 2), (26, 18),
    ],
    "tier3_medical": [
        # Fill in from CL's Pythia report
    ],
    "tier3_legal": [
        # Fill in from CL's Pythia report
    ],
    "tier3_finance": [
        # Fill in from CL's Pythia report
    ],
}


# ── Core Ablation Functions ───────────────────────────────────────────────

def get_binding_score(model, prompt, dest_idx, source_idx):
    """
    Get the full binding score matrix (n_layers x n_heads) for a single pair.
    Same logic as binding_template.run_binding_analysis, but for one pair.
    """
    tokens = model.to_tokens(prompt)
    _, cache = model.run_with_cache(tokens)

    scores = np.zeros((model.cfg.n_layers, model.cfg.n_heads))
    for layer in range(model.cfg.n_layers):
        attn = cache["pattern", layer]
        for head in range(model.cfg.n_heads):
            scores[layer, head] = attn[0, head, dest_idx, source_idx].item()

    return scores


def zero_ablate_hook(value, hook, head_idx):
    """
    Hook function that zeros out a specific head's output.
    Used with model.add_hook() to ablate individual heads.
    
    Args:
        value: the activation tensor (batch, pos, head, d_head)
        hook: the hook object (has hook.name)
        head_idx: which head to zero out
    """
    value[:, :, head_idx, :] = 0.0
    return value


def get_binding_score_with_ablation(model, prompt, dest_idx, source_idx, ablate_heads):
    """
    Get binding scores with specified heads zero-ablated.
    
    Args:
        model: HookedTransformer
        prompt: input string
        dest_idx: token index of destination (attending) token
        source_idx: token index of source (attended-to) token
        ablate_heads: list of (layer, head) tuples to ablate
    
    Returns:
        scores: np.array of shape (n_layers, n_heads)
    """
    # Set up hooks for ablation
    hooks = []
    for layer, head in ablate_heads:
        hook_name = f"blocks.{layer}.attn.hook_z"
        hook_fn = partial(zero_ablate_hook, head_idx=head)
        hooks.append((hook_name, hook_fn))

    # Run with hooks
    tokens = model.to_tokens(prompt)
    model.reset_hooks()
    
    for hook_name, hook_fn in hooks:
        model.add_hook(hook_name, hook_fn)

    _, cache = model.run_with_cache(tokens)
    model.reset_hooks()

    # Extract binding scores
    scores = np.zeros((model.cfg.n_layers, model.cfg.n_heads))
    for layer in range(model.cfg.n_layers):
        attn = cache["pattern", layer]
        for head in range(model.cfg.n_heads):
            scores[layer, head] = attn[0, head, dest_idx, source_idx].item()

    return scores


# ── Analysis Functions ────────────────────────────────────────────────────

def compute_binding_metrics(scores, threshold=0.2):
    """Compute summary metrics from a binding score matrix."""
    return {
        "mean": float(scores.mean()),
        "max": float(scores.max()),
        "above_threshold": int((scores > threshold).sum()),
        "strong": int((scores >= 0.5).sum()),
        "very_strong": int((scores >= 0.9).sum()),
    }


def run_single_ablation(model, pairs, ablate_heads, condition_name):
    """
    Run ablation for one condition across all pairs.
    
    Args:
        model: HookedTransformer
        pairs: list of (prompt, dest_idx, source_idx, label) tuples
        ablate_heads: list of (layer, head) tuples to ablate
        condition_name: string label for this ablation condition
    
    Returns:
        list of result dicts
    """
    results = []

    for prompt, dest, source, label in pairs:
        # Baseline (no ablation)
        baseline_scores = get_binding_score(model, prompt, dest, source)
        baseline_metrics = compute_binding_metrics(baseline_scores)

        # Ablated
        ablated_scores = get_binding_score_with_ablation(
            model, prompt, dest, source, ablate_heads
        )
        ablated_metrics = compute_binding_metrics(ablated_scores)

        # Compute deltas
        result = {
            "compound": label,
            "condition": condition_name,
            "heads_ablated": len(ablate_heads),
            "ablated_heads": str(ablate_heads),
            # Baseline
            "baseline_mean": baseline_metrics["mean"],
            "baseline_max": baseline_metrics["max"],
            "baseline_above_thresh": baseline_metrics["above_threshold"],
            "baseline_strong": baseline_metrics["strong"],
            "baseline_very_strong": baseline_metrics["very_strong"],
            # Ablated
            "ablated_mean": ablated_metrics["mean"],
            "ablated_max": ablated_metrics["max"],
            "ablated_above_thresh": ablated_metrics["above_threshold"],
            "ablated_strong": ablated_metrics["strong"],
            "ablated_very_strong": ablated_metrics["very_strong"],
            # Deltas
            "delta_mean": ablated_metrics["mean"] - baseline_metrics["mean"],
            "delta_max": ablated_metrics["max"] - baseline_metrics["max"],
            "delta_above_thresh": ablated_metrics["above_threshold"] - baseline_metrics["above_threshold"],
            "delta_strong": ablated_metrics["strong"] - baseline_metrics["strong"],
            "delta_very_strong": ablated_metrics["very_strong"] - baseline_metrics["very_strong"],
        }
        results.append(result)

        print(f"  {label}: mean {baseline_metrics['mean']:.4f} → {ablated_metrics['mean']:.4f} "
              f"(Δ {result['delta_mean']:+.4f}), "
              f"strong {baseline_metrics['strong']} → {ablated_metrics['strong']} "
              f"(Δ {result['delta_strong']:+d})")

    return results


def run_tiered_ablation(model, pairs_by_domain, tiers):
    """
    Run the full tiered ablation experiment.
    
    Args:
        model: HookedTransformer
        pairs_by_domain: dict of {domain_name: [(prompt, dest, source, label), ...]}
            Must include "controls" and at least one domain.
        tiers: dict matching TIERS_GPT2XL format
    
    Returns:
        all_results: list of result dicts
    """
    all_results = []

    # Flatten all pairs for tier 1 and tier 2 tests
    all_pairs = []
    for domain, pairs in pairs_by_domain.items():
        all_pairs.extend(pairs)

    # ── Experiment 1: Tier 1 Ablation (Universal Heads) ──
    print("=" * 70)
    print("EXPERIMENT 1: Tier 1 Ablation (Universal Compound Binding Heads)")
    print(f"Ablating: {tiers['tier1_universal']}")
    print(f"Prediction: Binding collapses for ALL compounds, all domains")
    print("=" * 70)

    for domain, pairs in pairs_by_domain.items():
        print(f"\n── {domain} ──")
        results = run_single_ablation(
            model, pairs, tiers["tier1_universal"],
            f"tier1_ablation_{domain}"
        )
        all_results.extend(results)

    # ── Experiment 2: Tier 2 Ablation (Domain Detectors) ──
    print("\n" + "=" * 70)
    print("EXPERIMENT 2: Tier 2 Ablation (Domain Detector Heads)")
    print(f"Ablating: {tiers['tier2_domain_detectors']}")
    print(f"Prediction: Domain differentiation lost, universal binding preserved")
    print("=" * 70)

    for domain, pairs in pairs_by_domain.items():
        print(f"\n── {domain} ──")
        results = run_single_ablation(
            model, pairs, tiers["tier2_domain_detectors"],
            f"tier2_ablation_{domain}"
        )
        all_results.extend(results)

    # ── Experiment 3: Tier 3 Ablation (Domain-Specific) ──
    # For each domain's unique heads, ablate and test ALL domains
    tier3_keys = [k for k in tiers.keys() if k.startswith("tier3_")]

    for tier3_key in tier3_keys:
        domain_name = tier3_key.replace("tier3_", "")
        heads = tiers[tier3_key]

        if not heads:
            print(f"\n⚠️  Skipping {tier3_key} — no heads defined")
            continue

        print("\n" + "=" * 70)
        print(f"EXPERIMENT 3: Tier 3 Ablation ({domain_name}-specific heads)")
        print(f"Ablating: {heads}")
        print(f"Prediction: Only {domain_name} compounds affected")
        print("=" * 70)

        for test_domain, pairs in pairs_by_domain.items():
            print(f"\n── Testing {test_domain} (ablating {domain_name} heads) ──")
            results = run_single_ablation(
                model, pairs, heads,
                f"tier3_{domain_name}_ablation_test_{test_domain}"
            )
            all_results.extend(results)

    return all_results


# ── Reporting ─────────────────────────────────────────────────────────────

def summarize_condition(results, condition_prefix):
    """Summarize results for a condition across all compounds."""
    matching = [r for r in results if r["condition"].startswith(condition_prefix)]
    if not matching:
        return None

    return {
        "condition": condition_prefix,
        "n_compounds": len(matching),
        "avg_delta_mean": np.mean([r["delta_mean"] for r in matching]),
        "avg_delta_strong": np.mean([r["delta_strong"] for r in matching]),
        "avg_delta_very_strong": np.mean([r["delta_very_strong"] for r in matching]),
        "avg_baseline_mean": np.mean([r["baseline_mean"] for r in matching]),
        "avg_ablated_mean": np.mean([r["ablated_mean"] for r in matching]),
        "pct_mean_change": (
            np.mean([r["delta_mean"] for r in matching]) /
            np.mean([r["baseline_mean"] for r in matching]) * 100
            if np.mean([r["baseline_mean"] for r in matching]) > 0 else 0
        ),
    }


def print_ablation_report(results):
    """Print a formatted summary of ablation results."""
    print("\n" + "=" * 70)
    print("ABLATION SUMMARY REPORT")
    print("=" * 70)

    # Group by condition
    conditions = sorted(set(r["condition"] for r in results))

    for condition in conditions:
        matching = [r for r in results if r["condition"] == condition]
        avg_delta_mean = np.mean([r["delta_mean"] for r in matching])
        avg_baseline = np.mean([r["baseline_mean"] for r in matching])
        avg_ablated = np.mean([r["ablated_mean"] for r in matching])
        avg_delta_strong = np.mean([r["delta_strong"] for r in matching])
        pct_change = (avg_delta_mean / avg_baseline * 100) if avg_baseline > 0 else 0

        print(f"\n{condition}")
        print(f"  Compounds: {len(matching)}")
        print(f"  Mean binding: {avg_baseline:.4f} → {avg_ablated:.4f} ({pct_change:+.1f}%)")
        print(f"  Avg Δ strong heads: {avg_delta_strong:+.1f}")

    # ── Tier-level summary ──
    print("\n" + "-" * 70)
    print("TIER-LEVEL SUMMARY")
    print("-" * 70)

    for tier_prefix, prediction in [
        ("tier1_ablation", "Universal binding should collapse across all domains"),
        ("tier2_ablation", "Domain differentiation should decrease, binding preserved"),
    ]:
        tier_results = [r for r in results if r["condition"].startswith(tier_prefix)]
        if tier_results:
            avg_delta = np.mean([r["delta_mean"] for r in tier_results])
            avg_base = np.mean([r["baseline_mean"] for r in tier_results])
            pct = (avg_delta / avg_base * 100) if avg_base > 0 else 0
            print(f"\n{tier_prefix}:")
            print(f"  Prediction: {prediction}")
            print(f"  Result: {pct:+.1f}% mean binding change across {len(tier_results)} compounds")

    # Tier 3 cross-domain check
    tier3_results = [r for r in results if r["condition"].startswith("tier3_")]
    if tier3_results:
        print(f"\nTier 3 (domain-specific):")
        print(f"  Prediction: Only matching domain should be affected")

        # Group by which domain's heads were ablated vs which domain was tested
        tier3_conditions = sorted(set(r["condition"] for r in tier3_results))
        for cond in tier3_conditions:
            matching = [r for r in results if r["condition"] == cond]
            avg_delta = np.mean([r["delta_mean"] for r in matching])
            avg_base = np.mean([r["baseline_mean"] for r in matching])
            pct = (avg_delta / avg_base * 100) if avg_base > 0 else 0

            # Parse condition to see if ablated domain matches tested domain
            # Format: tier3_{ablated}_ablation_test_{tested}
            parts = cond.split("_ablation_test_")
            if len(parts) == 2:
                ablated_domain = parts[0].replace("tier3_", "")
                tested_domain = parts[1]
                match_flag = "✅ MATCH" if ablated_domain == tested_domain else "  cross"
                print(f"  {match_flag} ablate {ablated_domain} → test {tested_domain}: {pct:+.1f}%")


# ── Export ────────────────────────────────────────────────────────────────

def save_ablation_csv(results, filepath):
    """Save all ablation results to CSV."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    fieldnames = [
        "compound", "condition", "heads_ablated", "ablated_heads",
        "baseline_mean", "baseline_max", "baseline_above_thresh",
        "baseline_strong", "baseline_very_strong",
        "ablated_mean", "ablated_max", "ablated_above_thresh",
        "ablated_strong", "ablated_very_strong",
        "delta_mean", "delta_max", "delta_above_thresh",
        "delta_strong", "delta_very_strong",
    ]

    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"Saved {len(results)} rows to {filepath}")


# ── Quick Test Function ──────────────────────────────────────────────────

def quick_ablation_test(model, prompt, dest_idx, source_idx, label, heads_to_ablate):
    """
    Quick test: show binding before and after ablating specific heads.
    Good for sanity-checking before running the full experiment.
    """
    print(f"\n{'=' * 50}")
    print(f"Quick ablation test: {label}")
    print(f"Ablating: {heads_to_ablate}")
    print(f"{'=' * 50}")

    baseline = get_binding_score(model, prompt, dest_idx, source_idx)
    ablated = get_binding_score_with_ablation(
        model, prompt, dest_idx, source_idx, heads_to_ablate
    )

    b_metrics = compute_binding_metrics(baseline)
    a_metrics = compute_binding_metrics(ablated)

    print(f"\n  Metric          Baseline    Ablated    Delta")
    print(f"  {'─' * 48}")
    print(f"  Mean binding    {b_metrics['mean']:.4f}      {a_metrics['mean']:.4f}     {a_metrics['mean'] - b_metrics['mean']:+.4f}")
    print(f"  Max binding     {b_metrics['max']:.4f}      {a_metrics['max']:.4f}     {a_metrics['max'] - b_metrics['max']:+.4f}")
    print(f"  Heads > 0.2     {b_metrics['above_threshold']:<11d}{a_metrics['above_threshold']:<11d}{a_metrics['above_threshold'] - b_metrics['above_threshold']:+d}")
    print(f"  Heads ≥ 0.5     {b_metrics['strong']:<11d}{a_metrics['strong']:<11d}{a_metrics['strong'] - b_metrics['strong']:+d}")
    print(f"  Heads ≥ 0.9     {b_metrics['very_strong']:<11d}{a_metrics['very_strong']:<11d}{a_metrics['very_strong'] - b_metrics['very_strong']:+d}")

    # Show which specific heads changed most
    delta_matrix = ablated - baseline
    big_changes = []
    for l in range(model.cfg.n_layers):
        for h in range(model.cfg.n_heads):
            d = delta_matrix[l, h]
            if abs(d) > 0.1:
                big_changes.append((l, h, d, baseline[l, h], ablated[l, h]))

    if big_changes:
        big_changes.sort(key=lambda x: abs(x[2]), reverse=True)
        print(f"\n  Biggest changes (|Δ| > 0.1):")
        for l, h, d, b, a in big_changes[:15]:
            print(f"    L{l}-H{h}: {b:.3f} → {a:.3f} (Δ {d:+.3f})")

    return baseline, ablated
