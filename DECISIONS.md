# DECISIONS.md — thatDangCircuit

> Dated entries only; no silent rewrites. Started 2026-06-12 — the repo
> predates the ledger, which is itself part of the story below.

## 2026-06-12 — Correction of record + Harness v2

### The correction (cause named honestly)
The 2025-era arch-b/GPT-2 results contained structural corruption,
independently replicated by six blind analysts (blind-study Stage 1,
2026-06-10/11): the "small" results carried medium geometry (24L/16H);
medium and large control files were byte-copies of their domain files
(those control comparisons had NEVER actually been run); duplicate sets
were cloned in all_models; a genuine xl control existed UNUSED; all of it
propagated into the pivots. **Cause: manual file renaming and copying
during a discouraged stretch, 2025** — the era predates this ledger and
the automation that replaced it. Recorded as provenance, not confession:
the repo told the tale; this entry writes the ending.

### Harness v2 (supersedes "repair" framing)
Rebuilt 2026-06-12: 5 categories × 5 models (gpt2-small/medium/large/xl +
pythia-1b), model-prefixed filenames, clean labels, and a revised pair
list — **pairs removed because they did not tokenize properly in Pythia:**

- [PAIR NAMES — Trisha to fill in verbatim]

Consequences, stated plainly:
- Old-era ↔ new-era numbers are NOT comparable, by design.
- The removed pairs were never part of Paper 1 (this repo's pair set
  EXPANDED on Paper 1); no published analysis is affected.
- Methods constraint adopted: cross-architecture binding comparisons
  must verify per-tokenizer pair integrity BEFORE running.
  (src/token_verify.py exists for this purpose.)

### The detour (logged because tracheability is sacred)
Repairs were performed in a renamed full clone (`~/Repos/FixthatDangCircuit`,
created and deleted same day) and merged back via local git pull. The merge
conflict itself was the hand-renaming era's last stand: four naming
conventions for xl files (all_, gpt2xl-, gpt2-xl-all_, gpt2xl-all_)
adjudicated in one commit; new-harness names won everywhere. Singular
truth restored.

### Verification
`audit_sources.py` (repo root, stdlib-only) — geometry per true
architecture, set-file distinctness per model (control ≠ domain), 25-group
coverage and concatenation integrity in all_models, within-model
fingerprint distinctness, cell hygiene. **ALL GREEN 2026-06-12**, run in
the fix copy and again post-merge in canonical. Rule of record: DATA_AUDIT
rows go green on CHECKS, never on completion.

### Open items to close this entry
- [ ] Pythia-1b rerun, all 5 batteries, on Harness v2 (current pythia-1b
      files are imported Paper-1-era data — wrong harness; the 2026-06-12
      09:41 all_models/pivot rebuild is therefore PROVISIONAL)
- [ ] Rebuild all_models + pivot after Pythia lands; rerun audit_sources.py
- [ ] Regenerate analysis/head_binding_averages.csv from the final
      aggregates (closes DATA_AUDIT row 6 with provenance)
- [ ] Fill in the removed pair names above

---

## 2026-07-04 — TL2 baseline: instrument provenance map + full-grid rerun

### Why this entry exists
TransformerLens 3 (TransformerBridge) has a genuine generation bug:
degenerate output ("the same time the same time") on evaluative prompts,
established by three-way comparison (raw HF / TL2 / TL3) on Pythia 2.8B,
2026-06-28 — see tmlr DECISIONS entry of that date. TL2 confirmed the
faithful wrapper; TL3 reserved for OLMo pending upstream fix. This repo's
results were regenerated under TL3 (commit f121947), so the instrument
question had to be settled here too.

### Finding: binding measurements are instrument-robust
Full TL2 rerun (2026-07-04, Colab A100) vs the committed TL3 baseline
shows drift ≤ 1e-4 on binding scores (e.g. 0.5408→0.5409), a handful of
rows per file, everything else byte-identical. Population-scale
confirmation of the 06-28 spot check: the TransformerBridge defect
invalidates GENERATION-derived outputs only (autoregressive compounding);
single-forward-pass measurements — everything in results/ — are
unaffected to the fourth decimal. The TL3 stain on this repo was
cosmetic. Rule of thumb adopted: one forward pass, instrument-robust;
anything with a loop, instrument-sensitive.

### Instrument provenance map (results/ datable by commit range)
- ≤ c4ef832 (initial commit): 2025-era data. CORRUPTED — see 2026-06-12
  correction entry. Never restore from this stratum expecting clean data;
  it is retained as provenance only.
- f121947 .. c2d3819: TL3/TransformerBridge era (includes Harness v2
  generation). Binding numbers valid per the drift finding above;
  no generation-derived outputs exist in results/.
- 2026-07-04 commit (this one): TL2 baseline, canonical going forward.

### Scope expansion: full Pythia suite
This morning's run expanded from the pending pythia-1b rerun to the FULL
Pythia suite on Harness v2 batteries: 160m, 410m, 1b, 2.8b, 6.9b, 12b
(untracked dirs now populated; pythia-1b Paper-1-era imports superseded).
Grid is now 4 GPT-2 + 6 Pythia = 10 models. The 2026-06-12 open items
remain UNCHECKED per the house rule (green on CHECKS, not completion):
they close when audit_sources.py runs ALL GREEN over the new grid.

### Scratchpad policy
results/pivot_binding.xlsx deleted intentionally. Excel files are
officially the scratchpad tier: untracked, disposable, no provenance.
(Optional follow-through: add `*.xlsx` to .gitignore.) Canonical
aggregates live as CSVs rebuilt by the pipeline, pending below.

### Open items
- [ ] Pin exact TL2 version in requirements.txt —
      transformer-lens==2.17.0 (verified identical in Colab AND local,
      2026-07-04, via importlib.metadata — the module exposes no
      __version__, fittingly)
      and stamp version into notebook output cells going forward
- [ ] audit_sources.py over the full 10-model grid → ALL GREEN closes
      this entry AND the 2026-06-12 open items (all_models + pivot
      rebuild in CSV form, head_binding_averages regen)
- [ ] Stash triage: two unnamed stashes on c2d3819 — inventory
      (`git stash show --stat`) before any drop; may contain the
      2026-07-03 backed-out TL2 experiment
- [ ] Baseline commit: modified CSVs + six Pythia dirs + xlsx deletion +
      docs/ + this entry, labeled `TL2 baseline: full binding rerun
      post-TransformerBridge (10-model grid, drift ≤1e-4)`

---

## 2026-07-04 — Follow-up experimental path added (DRAFT)

`docs/followup-path.md` added: five-phase post-TMLR design (repo rehab +
DOI, rebaseline with random-head/positive-control/behavioral endpoints,
redundancy-depth curve, Hydra direct-vs-total decomposition, LEACE-style
subspace erasure, OLMo developmental port). Status DRAFT — every phase
carries an empty ⟦PREDICT⟧ slot; slots are filled and committed BEFORE
any phase runs, per house pre-registration practice. Phase 0 doubles as
G5 prep (public repo + Zenodo DOI) and gates TMLR submission; Phases 1–5
wait behind the TMLR freeze. Semantics pending Trisha's red pen,
especially the Phase 5 developmental-redundancy prediction.
