# thatDangCircuit — Follow-up Experimental Path

> Drafted 2026-07-03 by Claude (Fable 5, claude.ai) at Trisha's request.
> Status: DRAFT — semantics pending Trisha's red pen. Phase 5 is the
> furthest-reaching claim and is explicitly flagged for her review.
>
> **Sequencing rule:** this path runs AFTER the TMLR freeze-and-submit.
> The only overlap is D6 (multi-head joint ablation), which lives in the
> tmlr repo per its approved spec
> (`tmlr/docs/superpowers/specs/2026-06-29-multihead-lexical-ablation-design.md`)
> and is NOT duplicated here. Phase 0 doubles as G5 prep (repo public +
> Zenodo DOI), which must complete BEFORE TMLR submission — the DOI is on
> the submission critical path; Phases 1–5 are not.
>
> **House ceremony:** every phase gets its predictions committed to
> DECISIONS.md before running. Prediction slots are marked ⟦PREDICT⟧ below
> — fill and commit, then run. This repo of all repos gets the full ritual.

## The reframe this path executes

The 2026 campaign established: the three-tier architecture is statistically
real, reproducible, cross-architecture — and causally inert under component
ablation. Steering shows U-shaped degradation with optimum at identity.
Rerouting is not the failure mode of the experiments; **rerouting is the
phenomenon** (cf. the Hydra effect — McGrath, Rahtz, Kramár, Mikulik &
Legg 2023, arXiv 2307.15771, verified 2026-07-03; follow-up: Rushing &
Nanda 2024, arXiv 2402.15390). The self-repair literature's sharpest
objection also applies to us: ablation effects measured at the output are
LOWER BOUNDS on component importance. This path answers that objection
quantitatively instead of rhetorically, then asks the question only this
program's infrastructure can ask cheaply: when does the redundancy form?

Every phase is designed so that both branches ship. No phase can fail;
each can only choose which finding it produces.

---

## Phase 0 — Pay the grief debt (repo rehabilitation + DOI)

**What:**
1. Consolidate the ~15 near-duplicate `*_pairs.py` into one canonical
   `src/compounds.py` — domain families as data, not code. Confirm the
   canonical set against `data/{finance,legal,medical}_compounds.csv`
   BEFORE deleting anything (git keeps the bodies regardless). Per
   CLAUDE.md: "confirm canonical before consolidating."
2. README: research question, methods triangle (ablation / cosine /
   steering), the null, the reframe, pointers to `analysis/findings.md`.
   One page. Known debt listed as known debt.
3. Secrets sweep (expected clean; verify), then: repo public → GitHub↔
   Zenodo integration → CITATION.cff with ORCID → tag v1.0.0 → concept
   DOI minted. Zenodo versioning means later phases land as v1.x without
   touching what the TMLR paper cites.

**Why first:** every experiment below iterates the compound set
programmatically; fifteen sources of truth is how the blind study got
hurt. And the DOI gates TMLR submission (CLAIMS G5).

**Effort:** 1–2 sessions, CC-heavy. No new experiments.

---

## Phase 1 — Rebaseline with teeth (cheap multipliers)

Three additions that retroactively strengthen every existing null and are
inherited by all later phases:

1. **Random-head baseline.** For each tier set, ablate matched random
   sets (same count, same layer distribution; ≥20 draws). If
   effect(tier) ≈ effect(random), tier membership carries no causal
   information — the WordPress-taxonomy claim gets an empirical spine.
   ⟦PREDICT: effect(tier) − effect(random) ≈ 0; commit a numeric bound⟧
2. **Positive control, formalized.** Early-MLP ablation L0–8 (April 2026)
   breaks binding; harden it into a scripted control so instrument
   sensitivity is on the record for every run that follows.
   ⟦PREDICT: control produces ≥ X binding drop / KL — set X from April data⟧
3. **Behavioral endpoints everywhere.** Every ablation from here forward
   reports generation accuracy + decision-point KL alongside the binding
   score. Rationale: TMLR C1 shows the binding metric is contaminated at
   late layers (BOS sinks, positional); a null on BEHAVIOR is immune to
   the metric critique. This also ties this repo's ablations to the
   token-competition mechanism (TMLR A2) — the program's two halves
   shaking hands.

**Effort:** ~a weekend. GPT-2 medium locally for iteration speed.

---

## Phase 2 — The redundancy-depth curve (headline experiment)

**What:** iterative exhaustion. Ablate the tier heads → identify
compensators that rise → ablate those too → repeat. Plot cumulative KL
and behavioral accuracy against heads-removed, with the Phase-1 positive
control plotted in the tail.

**Branches (both ship):**
- Curve breaks at N heads → "compound binding survives removal of the
  top-N binding heads; degradation onset at N (= X% of total attention)"
  — a MEASURED redundancy depth for a core linguistic capacity.
- Curve never breaks before the positive control fires → the instrument
  detects breakage fine; this function does not break by head removal.
  Wilder, also ships.

⟦PREDICT: onset N or no-onset; per model; commit before running⟧

**Models:** GPT-2 medium (dev) → GPT-2 XL + Pythia 2.8B (paper-grade,
Colab A100). **Compounds:** ≥3, one per TMLR trajectory class if possible
(cross-pollination with the taxonomy).

---

## Phase 3 — Freeze the Hydra (direct vs total effect)

**What:** McGrath methodology turned on our own data. Re-run tier
ablations with downstream activations FROZEN at clean-run values so
compensation is mechanically impossible; separately, decompose each
head's direct-path contribution to the endpoint (logits / binding
measurement point).

**Branches (both ship):**
- Direct effect ≈ 0 too → the heads weren't doing much even before
  compensation. The lower-bound loophole is welded shut; the null hardens.
- Direct effect substantial, total ≈ 0 → we have QUANTIFIED self-repair:
  "tier heads contribute X via the direct path; downstream components
  restore Y% under ablation." Independent replication of the Hydra
  effect in a new capacity domain — arguably the more publishable branch.

⟦PREDICT: direct-effect magnitude class per tier; commit before running⟧

**Note:** reuses Phase 2's harness plus a freezing hook. This phase is
the formal answer to "your null is a measurement ceiling."

---

## Phase 4 — Leave component-space (subspace erasure)

**What:** the ontology test the distributed-capacity note demanded:
"ablation tests components; steering tests directions; if the function
lives as a direction, match the ontology." Fit the binding direction from
existing activation caches; project it out of the residual stream at
EVERY layer simultaneously (LEACE-style — Belrose et al. 2023,
[verify exact cite before paper use]); measure binding + behavior.
Compensator heads can cover for an absent colleague; they cannot route
around a deleted subspace IF they all express one underlying feature —
which is exactly the hypothesis.

**Branches (both ship):**
- Erasure breaks binding → the function localizes to a SUBSPACE. This is
  the positive result the circuit hunt was actually after, at the right
  level of description. (Also explains the steering U-curve: single-layer
  interventions perturbed a feature that full-stack erasure removes.)
- Erasure doesn't break it → binding is not localizable at either the
  component or the linear-subspace level. A strong statement about what
  the current mech interp toolkit can grip.

⟦PREDICT: break / no-break; commit before running⟧

**Effort note:** new technique — budget learning time. Dev on GPT-2
medium first.

---

## Phase 5 — When does the Hydra grow? (developmental redundancy)
### ⚠️ Furthest-reaching phase — Trisha red-pen before this leaves DRAFT

**What:** port the Phase-2 redundancy-depth curve to OlmoSpelunking's
checkpoint branches (268 revisions already inventoried; binding
instrument already ported). Question: is redundancy present from early
training, or do networks start with genuinely load-bearing heads that
acquire backup as training proceeds?

**Why us:** Rushing & Nanda study self-repair in finished models. Nobody
has traced its FORMATION across training. The checkpoint-suite fluency +
working instrument make this cheap here and expensive everywhere else.
Bridges directly into Paper 2's territory (binding as developmental
artifact, shaped by diet) — self-repair becomes a developmental variable,
not just an inference-time nuisance.

**Branches (both ship):** redundancy-from-the-start vs redundancy-grows
are both firsts.

⟦PREDICT: early checkpoints show lower redundancy depth than late — i.e.,
the Hydra grows. Trisha to ratify or rewrite this prediction; it is the
one doing the most reaching⟧

**Scope guard:** runs on OLMo-2-0425-1B stage-1 checkpoints already on
disk first; the full 268-branch sweep only if the coarse pass shows
signal. Results live in OlmoSpelunking; this file only records the design
lineage.

---

## Write-up decision tree

- Phases 1–3 alone = the ablation paper ("Why I'm Not Writing the
  Ablation Paper" survives as the essay title either way; Phase 3's
  Hydra-replication branch makes it deliciously ironic).
- - Phase 4 = escalates to a statement about localization itself.
- - Phase 5 = the developmental paper / Paper-2 adjacency; venue thinking
  deferred until the coarse pass reports.

## Cost sketch

Phase 0: CC grunt work, 1–2 sessions. Phase 1: weekend. Phase 2: the big
one, compute-bound not judgment-bound. Phase 3: Phase-2 harness + hook.
Phase 4: new technique, learning-time budget. Phase 5: Phase-2 code
pointed at revision strings.

## Workbench flags accumulated in this design

McGrath et al. 2023 (Hydra effect; late-MLP max-likelihood-token
downregulation — the second motif also touches TMLR A2's decision point);
Rushing & Nanda 2024 (self-repair follow-up; notes self-repair first seen
in the IOI distribution); Belrose et al. 2023 LEACE [verify];
"ablation nulls are lower bounds under self-repair" as the objection
Phases 2–3 exist to answer.
