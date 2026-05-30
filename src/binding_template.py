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
        tokens = model.to_tokens(prompt)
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


# ── Model Info ────────────────────────────────────────────────────────

def print_model_info(model, model_name):
    """Print model architecture summary."""
    print(f"Model: {model_name}")
    print(f"Layers: {model.cfg.n_layers}")
    print(f"Heads: {model.cfg.n_heads}")
    print(f"d_model: {model.cfg.d_model}")
    print(f"Params: {sum(p.numel() for p in model.parameters())/1e6:.1f}M")
