# thatDangCircuit

**A mechanistic study of noun-noun compound binding that went looking for a circuit and found, carefully, that there isn't one.**

[![DOI](https://zenodo.org/badge/1267817772.svg)](https://doi.org/10.5281/zenodo.21604592)

## The question

Does compound binding — the network's pairing of a two-word term like *screen reader* into one concept — factorize into an identifiable circuit: a privileged head set, a layer band, a direction in residual-stream space? Or is it a distributed property of the trained network?

## The finding

**Distributed and redundant.** Three converging methods agree, and the convergence is the result:

1. **Head ablation.** Removing the six strongest binding heads (the "universal six") moves mean binding by ~1%; compensator heads absorb the loss. Mean ablation reproduces the null. Domain-specific head triples fail to selectively suppress binding in their own domain (<1.5% in every case).
2. **Residual-stream cosine analysis.** Compound and control representations diverge across a broad mid-network band, not at a spike; no layer offers clean single-direction separability.
3. **Projection steering** (the closing experiment). A candidate binding direction at L33, built from 176 compounds against controls and swept from suppression to 10× amplification against a random-direction null: aggregate binding is U-shaped around the identity, with no directional effect. The direction is real — specific late heads read from it — but it has no functional control over binding. The pre-registered prediction (amplify raises, suppress lowers) was falsified.

This is a negative localization result with a positive interpretive claim: the redundancy and resilience are themselves the finding. "Where is the binding circuit?" is the wrong shape of question for this capability in these models. The full write-up, with tables and per-head evidence, is **[`analysis/findings.md`](analysis/findings.md)** — the canonical document of this repository.

## Models and scope

GPT-2 (small → XL) and Pythia (1B, 2.8B). Compound terms span four professional domains — medical, legal, finance, and accessibility — plus matched weak-collocation controls. The steering and ablation results reported above are from GPT-2 XL; per-model notebooks cover the rest.

## Layout

| Path | What it is |
|---|---|
| `analysis/findings.md` | Canonical write-up. Start here. |
| `notebooks/exploration.ipynb` | The clean, reproducible steering experiment. **Generated** — rebuild with `python append_steering_cells.py`; do not hand-edit. |
| `notebooks/GPT2/`, `notebooks/Pythia/` | Per-model binding, ablation, and cosine notebooks. |
| `src/binding_template.py` | Reusable analysis functions (`run_binding_analysis`, `plot_heatmaps`, `save_binding_csv`). |
| `data/*_compounds.csv` | Compound pairs per domain. |
| `results/` | Per-model CSVs. `figures/` — generated heatmaps. |
| `DECISIONS.md` | Dated methodological decisions with rationale, recorded before results where applicable. |

## Reproducing

```bash
pip install -r requirements.txt
```

`transformer-lens` is pinned **exactly** at 2.17.0: TransformerLens major versions change measurement behavior (see DECISIONS 2026-07-04 on the TransformerBridge generation bug), and comparability with the committed results depends on the pin. Do not upgrade and re-run expecting the same numbers — that is not a bug in either version; it is why the pin exists.

## Status and open threads

The GPT-2 XL line of evidence is complete and closed. The MLP cosine analysis and the Pythia follow-ups are thinner — open threads, preserved as such rather than trimmed. This repository reports what was measured, including the falsified prediction; negative results are kept at full strength by policy.

## Relationship to other work

The binding–capability correlation that motivated this study was established behaviorally in Salas (2026), *Accessibility Concept Emergence in the Pythia Suite*. This repository's redundancy results are cited as population-level ablation evidence in a manuscript currently under review; the citation will be completed here upon publication.

## Citing

See `CITATION.cff`. Cite the archived release: Salas, T. (2026). *thatDangCircuit* (v1.0.0) [Software and data]. Zenodo. https://doi.org/10.5281/zenodo.21604593 — or cite all versions via the concept DOI, 10.5281/zenodo.21604592.

## License

MIT for code; CC BY 4.0 for data, results, figures, and documentation. See [`LICENSE`](LICENSE) for the split and full texts.
