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
