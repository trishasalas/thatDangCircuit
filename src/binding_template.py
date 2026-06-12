"""
Compound Binding Analysis Template
===================================
Reusable functions for running attention binding analysis
across any TransformerLens model with control and domain prompts.

Usage:
    1. Load your model
    2. Define your pairs as: (prompt, dest_idx, source_idx, label)
    3. Call run_binding_analysis() to get scores
    4. Call plot_heatmaps() to visualize
    5. Call save_binding_csv() to export

Example:
    model = HookedTransformer.from_pretrained("gpt2-medium")
    
    pairs = [
        ("A screen reader is", 3, 2, "reader_to_screen"),
        ("Alt text is important", 2, 1, "text_to_alt"),
    ]
    
    scores, summary = run_binding_analysis(model, pairs)
    plot_heatmaps(model, scores, "GPT-2 Medium: Domain Compounds")
    save_binding_csv(model, scores, "results/gpt2-medium/domain_binding.csv")
"""

import torch
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import csv
import os


# ── Core Analysis ─────────────────────────────────────────────────────

def verify_tokens(model, prompts):
    """Print token indices for a list of prompts so you can set dest/source correctly."""
    for p in prompts:
        tokens = model.to_tokens(p)
        print(f"\n{p}")
        indexed = [f"{i}:{model.to_string(tokens[0][i])}" for i in range(tokens.shape[1])]
        print(indexed)


def run_binding_analysis(model, pairs, threshold=0.2):
    """
    Run binding analysis for a list of (prompt, dest_idx, source_idx, label) tuples.
    
    Returns:
        scores_dict: {label: np.array of shape (n_layers, n_heads)}
        summary: list of dicts with stats per compound
    """
    scores_dict = {}
    summary = []

    for prompt, dest, source, label in pairs:
        # prepend_bos=True keeps token indices consistent across tokenizers:
        # GPT-2 prepends <|endoftext|> by default, NeoX/Pythia does not. The
        # dest/source indices in the pairs assume a BOS at position 0.
        tokens = model.to_tokens(prompt, prepend_bos=True)
        seq_len = tokens.shape[1]
        if dest >= seq_len or source >= seq_len:
            raise IndexError(
                f"{label!r}: dest={dest}/source={source} out of range for "
                f"{seq_len}-token prompt {prompt!r}. Token indices don't align "
                f"with this model's tokenizer — re-verify with verify_tokens()."
            )
        _, cache = model.run_with_cache(tokens)

        scores = np.zeros((model.cfg.n_layers, model.cfg.n_heads))
        for layer in range(model.cfg.n_layers):
            attn = cache["pattern", layer]
            for head in range(model.cfg.n_heads):
                scores[layer, head] = attn[0, head, dest, source].item()

        scores_dict[label] = scores

        stats = {
            "label": label,
            "max": scores.max(),
            "mean": scores.mean(),
            "above_threshold": int((scores > threshold).sum()),
            "strong": int((scores >= 0.5).sum()),
        }
        summary.append(stats)

        print(f"\n{label}")
        print(f"  Max: {stats['max']:.4f}  Mean: {stats['mean']:.4f}")
        print(f"  Above {threshold}: {stats['above_threshold']}  Strong (≥0.5): {stats['strong']}")

    return scores_dict, summary


def print_strong_heads(model, scores_dict, threshold=0.5):
    """Print all heads above threshold for each compound."""
    for label, scores in scores_dict.items():
        print(f"\n{label}")
        for layer in range(model.cfg.n_layers):
            for head in range(model.cfg.n_heads):
                score = scores[layer, head]
                if score >= threshold:
                    print(f"  L{layer}H{head}: {score:.4f}")


# ── Visualization ─────────────────────────────────────────────────────

def plot_heatmaps(model, scores_dict, title, cmap="Reds", save_path=None):
    """
    Plot binding heatmaps for all compounds in scores_dict.
    Automatically calculates grid layout.
    """
    n = len(scores_dict)
    cols = min(n, 4)
    rows = (n + cols - 1) // cols

    fig, axes = plt.subplots(rows, cols, figsize=(6 * cols, 5 * rows))

    # Handle single plot case
    if n == 1:
        axes = np.array([axes])
    axes_flat = axes.flatten()

    for ax, (label, scores) in zip(axes_flat, scores_dict.items()):
        sns.heatmap(
            scores, cmap=cmap, vmin=0, vmax=1,
            xticklabels=[f"H{h}" for h in range(model.cfg.n_heads)],
            yticklabels=[f"L{l}" for l in range(model.cfg.n_layers)],
            linewidths=0, ax=ax,
        )
        ax.set_title(label)
        ax.set_xlabel("Head")
        ax.set_ylabel("Layer")

    # Hide unused axes
    for ax in axes_flat[n:]:
        ax.set_visible(False)

    fig.suptitle(title, fontsize=16)
    plt.tight_layout()

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        fig.savefig(save_path, dpi=300, bbox_inches="tight")
        print(f"Saved: {save_path}")

    plt.show()


def plot_single_heatmap(model, scores, title, cmap="Reds", save_path=None):
    """Plot a single compound's binding heatmap."""
    fig, ax = plt.subplots(figsize=(14, 10))

    sns.heatmap(
        scores, cmap=cmap, vmin=0, vmax=1,
        xticklabels=[f"H{h}" for h in range(model.cfg.n_heads)],
        yticklabels=[f"L{l}" for l in range(model.cfg.n_layers)],
        cbar_kws={"label": "Binding Score"},
        linewidths=0, ax=ax,
    )
    ax.set_xlabel("Head")
    ax.set_ylabel("Layer")
    ax.set_title(title)
    plt.tight_layout()

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved: {save_path}")

    plt.show()


def plot_overlay(model, scores_a, scores_b, label_a, label_b, title, save_path=None):
    """
    Overlay two compounds: red = a only, blue = b only, purple = both.
    """
    n_layers = model.cfg.n_layers
    n_heads = model.cfg.n_heads
    
    rgb = np.ones((n_layers, n_heads, 3))

    for l in range(n_layers):
        for h in range(n_heads):
            a = scores_a[l, h]
            b = scores_b[l, h]
            if a > 0.1 or b > 0.1:
                rgb[l, h, 0] = 1 - b * 0.7       # red channel (less red when b is strong)
                rgb[l, h, 1] = 1 - max(a, b) * 0.8  # green channel (dark when either is strong)
                rgb[l, h, 2] = 1 - a * 0.7       # blue channel (less blue when a is strong)

    fig, ax = plt.subplots(figsize=(14, 10))
    ax.imshow(rgb, aspect="auto", interpolation="nearest")
    ax.set_xticks(range(n_heads))
    ax.set_xticklabels([f"H{h}" for h in range(n_heads)])
    ax.set_yticks(range(n_layers))
    ax.set_yticklabels([f"L{l}" for l in range(n_layers)])
    ax.set_xlabel("Head")
    ax.set_ylabel("Layer")
    ax.set_title(f"{title}\nRed = '{label_a}' | Blue = '{label_b}' | Purple = both")
    plt.tight_layout()

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        fig.savefig(save_path, dpi=300, bbox_inches="tight")
        print(f"Saved: {save_path}")

    plt.show()


# ── Export ────────────────────────────────────────────────────────────

def save_binding_csv(model, scores_dict, filepath, threshold=0.2):
    """Save all heads above threshold to CSV."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    rows = []
    for label, scores in scores_dict.items():
        for layer in range(model.cfg.n_layers):
            for head in range(model.cfg.n_heads):
                score = scores[layer, head]
                if score > threshold:
                    rows.append({
                        "compound": label,
                        "layer": layer,
                        "head": head,
                        "score": round(score, 4),
                    })

    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["compound", "layer", "head", "score"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved {len(rows)} rows to {filepath}")


def save_summary_csv(summary, filepath):
    """Save the summary stats to CSV."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["label", "max", "mean", "above_threshold", "strong"])
        writer.writeheader()
        for row in summary:
            writer.writerow({
                "label": row["label"],
                "max": round(row["max"], 4),
                "mean": round(row["mean"], 4),
                "above_threshold": row["above_threshold"],
                "strong": row["strong"],
            })

    print(f"Saved summary to {filepath}")


# ── Collision-proof run + save ────────────────────────────────────────
#
# Filenames are DERIVED from (model_tag, condition), never hand-typed, and a
# guard refuses to write if the loaded model doesn't have the layer count the
# tag implies. This makes the old "medium data saved into the small folder"
# bug structurally impossible: the model object has to agree with its label.

MODEL_LAYERS = {
    "gpt2-small": 12,
    "gpt2-medium": 24,
    "gpt2-large": 36,
    "gpt2-xl": 48,
    "pythia-1b": 16,
    "pythia-2.8b": 32,
}

# Compounds whose hand-set token indices DON'T transfer across tokenizers:
# GPT-2 (BPE) and Pythia (NeoX) segment these words differently, so a shared
# (dest, source) index points at different word-pieces per model. Excluded from
# the sweep so every model is compared on the identical 213-pair set.
CROSS_TOKENIZER_EXCLUDED = {
    "coaster_to_roller",
    "entry_to_redundant",
    "markup_to_semantic",
    "count_to_platelet",
    "resection_to_bowel",
    "depreciation_to_accelerated",
    "goodwill_to_impairment",
}


def drop_excluded(pairs):
    """Filter out CROSS_TOKENIZER_EXCLUDED labels (4th tuple element)."""
    return [p for p in pairs if p[3] not in CROSS_TOKENIZER_EXCLUDED]


def run_and_save(model, model_tag, condition, pairs,
                 results_dir=None, threshold=0.2):
    """Run binding analysis and save self-identifying CSVs.

    Writes:
        {results_dir}/{model_tag}/{model_tag}_{condition}_binding.csv
        {results_dir}/{model_tag}/{model_tag}_{condition}_summary.csv

    results_dir defaults to the repo-root ``results/`` (resolved from this
    file's location, NOT the cwd) so notebooks run from notebooks/<X>/ write
    to the same place as scripts run from the repo root — avoiding the
    relative-path scatter that produced notebooks/*/results/ duplicates.

    Guard: if model_tag is a known size, the loaded model's n_layers MUST
    match — otherwise we raise instead of mislabeling the output.
    """
    if results_dir is None:
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        results_dir = os.path.join(repo_root, "results")
    expected = MODEL_LAYERS.get(model_tag)
    if expected is not None and model.cfg.n_layers != expected:
        raise ValueError(
            f"Refusing to save: model_tag={model_tag!r} implies {expected} layers "
            f"but the loaded model has {model.cfg.n_layers}. Wrong model loaded?"
        )

    scores, summary = run_binding_analysis(model, pairs, threshold)

    outdir = os.path.join(results_dir, model_tag)
    binding_path = os.path.join(outdir, f"{model_tag}_{condition}_binding.csv")
    summary_path = os.path.join(outdir, f"{model_tag}_{condition}_summary.csv")
    save_binding_csv(model, scores, binding_path, threshold)
    save_summary_csv(summary, summary_path)
    return scores, summary


# ── Model Info ────────────────────────────────────────────────────────

def print_model_info(model, model_name):
    """Print model architecture summary."""
    print(f"Model: {model_name}")
    print(f"Layers: {model.cfg.n_layers}")
    print(f"Heads: {model.cfg.n_heads}")
    print(f"d_model: {model.cfg.d_model}")
    print(f"Params: {sum(p.numel() for p in model.parameters())/1e6:.1f}M")
