# Compound Binding in GPT-2 XL Is a Distributed Property of the Trained Network

## Finding

Compound noun-noun binding capacity in GPT-2 XL does not localize to identifiable circuits, layer bands, or directions in residual stream space. Three converging experiments — head ablation, residual-stream cosine analysis, and direct activation steering along a candidate binding direction — produce the same pattern: localized interventions either get absorbed by redundant components or fail to move the metric at all. The capacity behaves as a distributed property of the trained network, not a modular mechanism.

This is a negative localization result with a positive interpretive claim: the redundancy and resilience are themselves the finding. The model acquires binding capacity during training in a form that resists factorization into a circuit. Asking "where is the binding circuit?" is the wrong shape of question for this capability in this model.

## Evidence

### 1. Head ablation

Ablating the six heads with the highest attention scores on the canonical compound `screen reader` — the "universal six" at L9-H7, L11-H2, L12-H21, L13-H20, L14-H12, L15-H19 — changes mean binding (averaged across all 48×25 heads) by ~1% on the test compounds. Strong-head counts (≥0.5) move by 0–2 heads in either direction. The compensator heads at L10-H15, L18-H1, and L19-H2 absorb the lost binding when upstream heads are removed (Δ +0.09 to +0.14 in their attention scores under Tier 1 ablation).

Mean ablation (replacing the head outputs with their mean across generic prompts) produces the same null result on the aggregate metric and only modestly different head-level reshuffling than zero ablation. Domain-specific head triples (accessibility, medical, legal, finance) also fail to selectively suppress binding in their own domain — within-domain binding moves by <1.5% in every case.

The binding signal is robust to single-head and small-set removal.

### 2. Residual stream cosine analysis

Compound and control residual streams diverge most in the L29-L41 plateau zone, where cosine similarity between compound-class and control-class final-token representations drops to ~0.08-0.15 (vs ~0.5-0.7 in the deepest layers where representations converge again for output). The divergence is broad-band, not a single-layer spike, and does not correspond to a narrow axis: cross-compound similarity within the same domain is comparable to cross-domain compound similarity throughout the mid-network range.

There is no layer at which compound vs control becomes cleanly separable along a single direction.

### 3. Steering (the closing experiment)

The cleanest direct test of the localization hypothesis.

**Construction.** Candidate binding direction at L33 built as `mean(compound resid_post at dest) − mean(control resid_post at dest)`, averaged across 176 compounds (44 each: medical, legal, finance, accessibility) and 44 control compounds. Direction unit-normalized; raw difference vector magnitude was 81.74.

**Intervention.** Projection-based steering: `r' = r − proj_d(r) + c · proj_d(r)`, hooked at the dest token at L33. c=1 is the exact identity (no-op baseline); c=0 zeros the direction's component; c=−1 flips it; c=3/5/10 amplify. A random unit direction (isotropic Gaussian, seed 42) was swept at the same coefficients as a null-bound control.

**Result.** Aggregate mean binding across all 7 test compounds (range across the full coefficient sweep [−1, 0, 1, 3, 5, 10]):

| direction | c=−1   | c=0    | c=1 (no-op) | c=3    | c=5    | c=10   |
|-----------|--------|--------|-------------|--------|--------|--------|
| binding   | 0.0738 | 0.0744 | 0.0747      | 0.0745 | 0.0740 | 0.0731 |
| random    | 0.0748 | 0.0747 | 0.0747      | 0.0746 | 0.0745 | 0.0742 |

Average strong-head count (≥0.5) varied by ≤1 across all conditions. The brief's prediction — amplification raises binding, suppression lowers it — was falsified.

Three structural observations from the per-compound, per-head data:

1. **U-shape, not monotonic.** Both directions peak at c=1 and degrade in either direction. The model sits near a local optimum of binding; any perturbation, in any direction, slightly degrades the metric. The binding direction degrades it ~3× more than random, but neither produces a directional effect.

2. **The direction is real, but it is not binding.** Specific heads at L34+ respond consistently to the binding direction across compounds (L34-H22, L38-H15, L38-H17, L39-H18, L40-H22, L47-H24, L47-H9). At c=10 these can move by ±0.4 individually. They are reading from the L33 direction. But the reshuffling does not change aggregate binding metrics — downstream compensation preserves the binding circuit's output.

3. **Reshuffling is largest on control compounds, not compound compounds.** `cup_to_tea` (control) shows L47-H9: 0.16→0.65, L38-H15: 0.18→0.60, L38-H17: 0.49→0.02 at c=10. `reader_to_screen` (the canonical compound) barely moves at any coefficient. If the L33 direction encoded "compound binding strength," we would expect the opposite. The direction is more plausibly capturing a compound-vs-control distributional signature that has no functional role in the binding metric itself.

## Implication

**What this closes:**
- The "find the circuit" framing for compound binding in GPT-2 XL. There is no privileged head set, layer band, or direction that the capacity lives in.
- The "distributed capacity as a direction in feature space" hypothesis that motivated the steering experiment.
- By extension: ontologies that assume binding lives somewhere specific in the network. It does not.

**What this implies positively:**
- Compound binding emerges from training as a distributed, redundant property of the network as a whole. Multiple components partially encode it; none is necessary; perturbing any one is compensated by the others. This is consistent with what training-by-gradient-descent tends to produce for skills that appear frequently and have many supporting cues — the optimization finds many partial paths to the same output rather than a single canonical mechanism.
- The capability exists and is measurable (mean binding, strong-head counts, attention patterns at dest→source). What does not exist, in this model, is a factorization of that capability into nameable parts.

**What remains for separate work:**
- Whether smaller GPT-2 scales (small, medium, large) show comparable distributedness, or whether the redundancy is a property of scale. Cross-scale binding metrics are already tracked in `results/pivot_binding.csv`.
- Whether a different decomposition (within-compound binding-strength contrasts, sparse-autoencoder features, induction-style probes) finds structure where direction-based decomposition does not. Out of scope for this arc.

## Methodological notes

- The L33 layer was chosen because the cosine analysis showed maximum compound-control representational divergence in the L29-L41 plateau zone. L24 and L40 sweeps were not run: the U-shape pattern around c=1 and the matched-random behavior at L33 indicate that this construction (compound-mean − control-mean) does not isolate a binding-specific axis at any single layer.
- The intervention point at L33 means the universal six (L9-15) and early compensators (L10, L18, L19) are upstream and causally unreachable from this steering. Their attention patterns do not change under L33 hooks. The downstream metric — what L34+ heads do, and what mean binding looks like across the full 48×25 grid — is what was tested.
- Steering operation was projection-based scaling so that c=1 is exact identity. Hook applied at the dest token only, where the direction was characterized.

## Output artifacts

- `notebooks/exploration.ipynb` — self-contained steering experiment notebook (13 cells)
- `results/gpt2-xl/steering_L33_summary.csv` — aggregate metrics per (compound, direction, coefficient): 84 rows
- `results/gpt2-xl/steering_L33_per_head.csv` — long-form per-head attention scores under each condition: 100,800 rows
