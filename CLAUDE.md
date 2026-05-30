# CLAUDE.md — thatDangCircuit

Extends `../CLAUDE.md` (read it for framing + shared rules). This file is the
repo-specific layer.

## What this is

A mechanistic study asking: **does noun-noun compound binding factorize into an
identifiable circuit, or is it a distributed property of the trained network?**
Models: GPT-2 (small → XL) and Pythia (1B / 2.8B). Compound terms span medical,
legal, finance, and (as one domain among several) accessibility.

**Finding so far:** binding is **distributed and redundant**, not circuit-localized.
Three converging methods agree — head ablation (removing the "universal six" heads
moves mean binding <1% because compensator heads absorb it), residual-stream cosine
analysis, and projection steering (U-shaped degradation at the identity scale; the
compound−control direction is real but has no functional control over binding). This
is a clean **negative result** — preserve it as such; don't overstate it as "found
the circuit."

## Layout

- `analysis/findings.md` — **the canonical write-up.** Start here; update it when
  conclusions change.
- `notebooks/exploration.ipynb` — the clean, reproducible steering experiment.
  **Regenerate it with `python append_steering_cells.py`**, which rebuilds the
  notebook from scratch (drops abandoned ablation cells, keeps the 10 steering
  cells). Don't hand-edit the steering notebook — edit the generator.
- `notebooks/GPT2/`, `notebooks/Pythia/` — per-model binding/ablation/cosine notebooks.
- `src/binding_template.py` — reusable analysis funcs (run_binding_analysis,
  plot_heatmaps, save_binding_csv). Prefer extending this.
- `data/*_compounds.csv` — compound pairs per domain.
- `results/` — CSVs per model. `figures/` — generated heatmaps.

## Known debt (be aware, don't silently "fix")

- **15 near-duplicate `*_pairs.py`** in `src/` (medical_pairs, final_medical_pairs,
  expanded_domain_pairs, …). There's no single source of truth yet. If asked to
  consolidate, confirm which is canonical first — don't guess.
- MLP cosine analysis (`mlp_cosine_analysis.ipynb`) and the Pythia follow-ups are
  thinner than the GPT-2 work — open threads, not finished.
- `results/gpt2-xl/steering_L33_per_head.csv` is ~5.5 MB and committed; it's a
  derived artifact (regenerable) — LFS candidate if the repo grows.

## No README

There's no project README, only `analysis/findings.md`. If you need an overview,
read that.
