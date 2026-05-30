"""Rebuild notebooks/exploration.ipynb as a clean, self-contained steering experiment.

Drops all prior ablation cells, keeps only:
  - imports
  - model load
  - test_pairs definition
  - the 10 steering cells

Run from repo root: python append_steering_cells.py
Idempotent on re-run (overwrites the notebook with the same content each time).
"""
import json
import uuid
from pathlib import Path

NB_PATH = Path(__file__).parent / "notebooks" / "exploration.ipynb"


def md_cell(source: str) -> dict:
    return {
        "cell_type": "markdown",
        "id": uuid.uuid4().hex[:12],
        "metadata": {},
        "source": source,
    }


def code_cell(source: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "id": uuid.uuid4().hex[:12],
        "metadata": {},
        "outputs": [],
        "source": source,
    }


BOOTSTRAP = [
    md_cell(
        "# Steering Experiment: Universal Compound-Binding Direction in GPT-2 XL\n"
        "\n"
        "Tests whether the universal compound-binding capacity lives as a *direction* in residual stream space at L33.\n"
        "\n"
        "**Setup:**\n"
        "- Build the binding direction as `mean(compound resid_post at dest) − mean(control resid_post at dest)` at L33, unit-normalized.\n"
        "- Steer via projection: `r' = r − proj_d(r) + c · proj_d(r)`. So **c=1 is exact no-op (baseline)**, c=0 zeros the binding component, c=−1 flips it, c=3/5/10 amplify.\n"
        "- Hook fires at the `dest` token only (where the direction was characterized; matches the position read by the binding metric).\n"
        "- Sweep over a random unit direction at the same coefficients as a null-bound control.\n"
        "\n"
        "**Causal caveat:** L33 steering can only affect heads at layer ≥ 33. The universal six (L9–15) and early compensators (L10, L18, L19) are upstream and *cannot* move under this intervention — that's expected, not a bug. The test here is whether the L33 direction is load-bearing for *downstream* binding behavior."
    ),
    code_cell(
        "import torch\n"
        "import numpy as np\n"
        "import pandas as pd\n"
        "from functools import partial\n"
        "from transformer_lens import HookedTransformer\n"
        "import logging\n"
        "logging.getLogger('transformer_lens').setLevel(logging.ERROR)"
    ),
    code_cell(
        "model_name = 'gpt2-xl'\n"
        "model = HookedTransformer.from_pretrained(model_name)\n"
        "print(f'Model: {model_name}')\n"
        "print(f'Layers: {model.cfg.n_layers}, Heads: {model.cfg.n_heads}')"
    ),
    code_cell(
        "# Canonical test compounds for the binding metric.\n"
        "# (prompt, dest_idx, source_idx, label, domain)\n"
        "test_pairs = [\n"
        "    ('A screen reader is',          3, 2, 'reader_to_screen',   'acc'),\n"
        "    ('The skip link allows',        3, 2, 'link_to_skip',       'acc'),\n"
        "    ('She drank cold water',        4, 3, 'water_to_cold',      'ctrl'),\n"
        "    ('My tea cup is pink',          3, 2, 'cup_to_tea',         'ctrl'),\n"
        "    ('The blood pressure reading',  3, 2, 'pressure_to_blood',  'med'),\n"
        "    ('The due process clause',      3, 2, 'process_to_due',     'legal'),\n"
        "    ('The cash flow statement',     3, 2, 'flow_to_cash',       'finance'),\n"
        "]\n"
        "\n"
        "# Sanity-check tokenization of each prompt (dest/source indices were hand-verified for gpt2-xl).\n"
        "for prompt, dest, source, label, domain in test_pairs:\n"
        "    toks = model.to_tokens(prompt)[0]\n"
        "    print(f'{label:>22s} [{domain:>7s}]  dest={dest}({model.to_string(toks[dest])!r:>10s})  '\n"
        "          f'source={source}({model.to_string(toks[source])!r:>10s})')"
    ),
]

STEERING = [
    code_cell(
        "# Load the full compound + control pair lists.\n"
        "import sys\n"
        "sys.path.insert(0, '../src')\n"
        "\n"
        "from final_medical_pairs import medical_pairs\n"
        "from final_legal_pairs import legal_pairs\n"
        "from final_finance_pairs import finance_pairs\n"
        "from final_domain_pairs import all_domain_pairs as accessibility_pairs\n"
        "from final_control_pairs import all_control_pairs\n"
        "\n"
        "compound_pairs_all = medical_pairs + legal_pairs + finance_pairs + accessibility_pairs\n"
        "control_pairs_all = all_control_pairs\n"
        "\n"
        "print(f'compounds: {len(compound_pairs_all)} '\n"
        "      f'(medical {len(medical_pairs)}, legal {len(legal_pairs)}, '\n"
        "      f'finance {len(finance_pairs)}, accessibility {len(accessibility_pairs)})')\n"
        "print(f'controls:  {len(control_pairs_all)}')"
    ),
    code_cell(
        "# Build the binding direction at L33 from resid_post at each pair's dest position.\n"
        "STEER_LAYER = 33\n"
        "HOOK_RESID = f'blocks.{STEER_LAYER}.hook_resid_post'\n"
        "\n"
        "def mean_resid_at_dest(pairs, hook_name):\n"
        "    accumulator = None\n"
        "    for prompt, dest, source, label in pairs:\n"
        "        toks = model.to_tokens(prompt)\n"
        "        _, cache = model.run_with_cache(toks, names_filter=hook_name)\n"
        "        v = cache[hook_name][0, dest].detach()  # (d_model,)\n"
        "        accumulator = v.clone() if accumulator is None else accumulator + v\n"
        "    return accumulator / len(pairs)\n"
        "\n"
        "print('Collecting compound mean resid_post at L33 dest positions...')\n"
        "compound_mean = mean_resid_at_dest(compound_pairs_all, HOOK_RESID)\n"
        "print(f'  ||compound_mean|| = {compound_mean.norm().item():.4f}')\n"
        "\n"
        "print('Collecting control mean resid_post at L33 dest positions...')\n"
        "control_mean = mean_resid_at_dest(control_pairs_all, HOOK_RESID)\n"
        "print(f'  ||control_mean||  = {control_mean.norm().item():.4f}')\n"
        "\n"
        "direction_raw = compound_mean - control_mean\n"
        "binding_scale = direction_raw.norm().item()\n"
        "binding_direction = direction_raw / binding_scale  # unit vector\n"
        "\n"
        "cos_compound = torch.nn.functional.cosine_similarity(compound_mean, binding_direction, dim=0).item()\n"
        "cos_control = torch.nn.functional.cosine_similarity(control_mean, binding_direction, dim=0).item()\n"
        "print(f'\\n||compound - control|| = {binding_scale:.4f}')\n"
        "print(f'cos(compound_mean, binding_dir) = {cos_compound:+.4f}')\n"
        "print(f'cos(control_mean,  binding_dir) = {cos_control:+.4f}')\n"
        "print('(compound should project more positively than control — sanity check)')"
    ),
    code_cell(
        "# Random unit-direction control. Same dimensionality, isotropic Gaussian, unit norm.\n"
        "torch.manual_seed(42)\n"
        "_rand = torch.randn_like(binding_direction)\n"
        "random_direction = _rand / _rand.norm()\n"
        "\n"
        "cos_br = torch.nn.functional.cosine_similarity(binding_direction, random_direction, dim=0).item()\n"
        "print(f'cos(binding, random) = {cos_br:+.4f}   (should be near 0)')"
    ),
    code_cell(
        "# Steering hook: project value at `position` onto `direction`, scale projection by `coeff`.\n"
        "# r' = r - proj_d(r) + coeff * proj_d(r)\n"
        "# coeff=1 is exact no-op; coeff=0 zeros the component; coeff=-1 flips it; coeff>1 amplifies.\n"
        "\n"
        "def project_steer_hook(value, hook, direction, coeff, position):\n"
        "    r = value[:, position, :]  # (batch, d_model)\n"
        "    proj_mag = (r * direction).sum(dim=-1, keepdim=True)  # (batch, 1)\n"
        "    proj_vec = proj_mag * direction  # (batch, d_model)\n"
        "    value[:, position, :] = r - proj_vec + coeff * proj_vec\n"
        "    return value\n"
        "\n"
        "def measure_steering(pair, direction, coeff, steer_layer=STEER_LAYER):\n"
        "    '''Run model on `pair` with steering at `steer_layer` resid_post (dest position).\n"
        "    Returns the (48, 25) attention score matrix at attn[dest, source].'''\n"
        "    prompt, dest, source, label = pair\n"
        "    tokens = model.to_tokens(prompt)\n"
        "    \n"
        "    model.reset_hooks()\n"
        "    hook_name = f'blocks.{steer_layer}.hook_resid_post'\n"
        "    model.add_hook(hook_name, partial(project_steer_hook,\n"
        "                                      direction=direction,\n"
        "                                      coeff=coeff,\n"
        "                                      position=dest))\n"
        "    _, cache = model.run_with_cache(tokens)\n"
        "    model.reset_hooks()\n"
        "    \n"
        "    scores = np.zeros((model.cfg.n_layers, model.cfg.n_heads))\n"
        "    for l in range(model.cfg.n_layers):\n"
        "        attn = cache['pattern', l]\n"
        "        for h in range(model.cfg.n_heads):\n"
        "            scores[l, h] = attn[0, h, dest, source].item()\n"
        "    return scores"
    ),
    code_cell(
        "# Sweep: binding direction at L33 across coefficients, for each test compound.\n"
        "# Baseline is c=1 (the projection identity). Biggest-changes lists are vs c=1.\n"
        "\n"
        "COEFFS = [-1.0, 0.0, 1.0, 3.0, 5.0, 10.0]\n"
        "steering_results = []\n"
        "steering_scores = {}  # (label, direction, coeff) -> (48,25) array\n"
        "\n"
        "print(f'\\n{\"=\"*86}')\n"
        "print(f'BINDING DIRECTION at L{STEER_LAYER}  (||compound - control|| = {binding_scale:.4f})')\n"
        "print(f'{\"=\"*86}')\n"
        "\n"
        "for prompt, dest, source, label, domain in test_pairs:\n"
        "    pair = (prompt, dest, source, label)\n"
        "    print(f'\\n--- {label} [{domain}] ---')\n"
        "    print(f'  {\"c\":>5s}  {\"mean\":>7s}  {\"max\":>7s}  {\"≥0.2\":>5s} {\"≥0.5\":>5s} {\"≥0.9\":>5s}   biggest |Δ|>0.1 vs c=1')\n"
        "    \n"
        "    s_base = measure_steering(pair, binding_direction, 1.0)  # c=1 is no-op baseline\n"
        "    \n"
        "    for c in COEFFS:\n"
        "        s = measure_steering(pair, binding_direction, c)\n"
        "        n02 = int((s >= 0.2).sum())\n"
        "        n05 = int((s >= 0.5).sum())\n"
        "        n09 = int((s >= 0.9).sum())\n"
        "        \n"
        "        delta = s - s_base\n"
        "        changes = [(l, h, delta[l, h], s_base[l, h], s[l, h])\n"
        "                   for l in range(48) for h in range(25) if abs(delta[l, h]) > 0.1]\n"
        "        changes.sort(key=lambda x: -abs(x[2]))\n"
        "        change_str = ' | '.join(f'L{l}-H{h}:{b:.2f}→{a:.2f}({d:+.2f})'\n"
        "                                for l, h, d, b, a in changes[:4]) or '—'\n"
        "        \n"
        "        print(f'  {c:>5.1f}  {s.mean():>7.4f}  {s.max():>7.4f}  '\n"
        "              f'{n02:>5d} {n05:>5d} {n09:>5d}   {change_str}')\n"
        "        \n"
        "        steering_results.append({\n"
        "            'label': label, 'domain': domain, 'direction': 'binding',\n"
        "            'coeff': c,\n"
        "            'mean': float(s.mean()), 'max': float(s.max()),\n"
        "            'n_ge_0.2': n02, 'n_ge_0.5': n05, 'n_ge_0.9': n09,\n"
        "            'n_changes_gt_0.1': len(changes),\n"
        "        })\n"
        "        steering_scores[(label, 'binding', c)] = s"
    ),
    code_cell(
        "# Sweep: random control direction at same coefficients. If binding metrics move similarly under\n"
        "# random steering as under binding-direction steering, we don't have a binding-specific direction.\n"
        "\n"
        "print(f'\\n{\"=\"*86}')\n"
        "print(f'RANDOM CONTROL DIRECTION at L{STEER_LAYER}  (unit vector; cos with binding = {cos_br:+.4f})')\n"
        "print(f'{\"=\"*86}')\n"
        "\n"
        "for prompt, dest, source, label, domain in test_pairs:\n"
        "    pair = (prompt, dest, source, label)\n"
        "    print(f'\\n--- {label} [{domain}] ---')\n"
        "    print(f'  {\"c\":>5s}  {\"mean\":>7s}  {\"max\":>7s}  {\"≥0.2\":>5s} {\"≥0.5\":>5s} {\"≥0.9\":>5s}   biggest |Δ|>0.1 vs c=1')\n"
        "    \n"
        "    s_base = measure_steering(pair, random_direction, 1.0)\n"
        "    \n"
        "    for c in COEFFS:\n"
        "        s = measure_steering(pair, random_direction, c)\n"
        "        n02 = int((s >= 0.2).sum())\n"
        "        n05 = int((s >= 0.5).sum())\n"
        "        n09 = int((s >= 0.9).sum())\n"
        "        \n"
        "        delta = s - s_base\n"
        "        changes = [(l, h, delta[l, h], s_base[l, h], s[l, h])\n"
        "                   for l in range(48) for h in range(25) if abs(delta[l, h]) > 0.1]\n"
        "        changes.sort(key=lambda x: -abs(x[2]))\n"
        "        change_str = ' | '.join(f'L{l}-H{h}:{b:.2f}→{a:.2f}({d:+.2f})'\n"
        "                                for l, h, d, b, a in changes[:4]) or '—'\n"
        "        \n"
        "        print(f'  {c:>5.1f}  {s.mean():>7.4f}  {s.max():>7.4f}  '\n"
        "              f'{n02:>5d} {n05:>5d} {n09:>5d}   {change_str}')\n"
        "        \n"
        "        steering_results.append({\n"
        "            'label': label, 'domain': domain, 'direction': 'random',\n"
        "            'coeff': c,\n"
        "            'mean': float(s.mean()), 'max': float(s.max()),\n"
        "            'n_ge_0.2': n02, 'n_ge_0.5': n05, 'n_ge_0.9': n09,\n"
        "            'n_changes_gt_0.1': len(changes),\n"
        "        })\n"
        "        steering_scores[(label, 'random', c)] = s"
    ),
    code_cell(
        "# Cross-compound summary: averaged metrics per (direction, coeff). Reveals whether\n"
        "# the direction systematically moves binding (vs single-compound noise).\n"
        "\n"
        "summary = pd.DataFrame(steering_results)\n"
        "agg = summary.groupby(['direction', 'coeff']).agg(\n"
        "    mean_binding=('mean', 'mean'),\n"
        "    max_binding=('max', 'mean'),\n"
        "    avg_n_strong=('n_ge_0.5', 'mean'),\n"
        "    avg_n_very_strong=('n_ge_0.9', 'mean'),\n"
        ").reset_index()\n"
        "\n"
        "print('Averaged across all test compounds:')\n"
        "print(agg.to_string(index=False))\n"
        "\n"
        "print('\\nPer-compound detail:')\n"
        "print(summary.to_string(index=False))"
    ),
    code_cell(
        "# Save outputs: summary CSV + long-form per-head deltas for follow-up analysis.\n"
        "import os\n"
        "results_dir = f'../results/{model_name}'\n"
        "os.makedirs(results_dir, exist_ok=True)\n"
        "\n"
        "summary_path = f'{results_dir}/steering_L{STEER_LAYER}_summary.csv'\n"
        "summary.to_csv(summary_path, index=False)\n"
        "\n"
        "# Long-form per-head scores: one row per (label, direction, coeff, layer, head)\n"
        "rows = []\n"
        "for (label, direction, coeff), s in steering_scores.items():\n"
        "    domain = next(d for p, _, _, lab, d in test_pairs if lab == label)\n"
        "    for l in range(48):\n"
        "        for h in range(25):\n"
        "            rows.append({\n"
        "                'label': label, 'domain': domain,\n"
        "                'direction': direction, 'coeff': coeff,\n"
        "                'layer': l, 'head': h, 'score': float(s[l, h]),\n"
        "            })\n"
        "perhead = pd.DataFrame(rows)\n"
        "perhead_path = f'{results_dir}/steering_L{STEER_LAYER}_per_head.csv'\n"
        "perhead.to_csv(perhead_path, index=False)\n"
        "\n"
        "print(f'Saved:')\n"
        "print(f'  {summary_path}  ({len(summary)} rows)')\n"
        "print(f'  {perhead_path}  ({len(perhead)} rows)')"
    ),
    md_cell(
        "### Interpretation guide\n"
        "\n"
        "**What to look for in the binding-direction table:**\n"
        "- Does mean binding (across all 48×25 heads) move monotonically with coefficient? c=−1 < c=0 < c=1 < c=3 < c=5 < c=10?\n"
        "- Do the ≥0.5 / ≥0.9 strong-head counts respond, especially at heads with layer ≥ 33 (which are the only ones causally reachable from L33)?\n"
        "- The biggest-changes lists should be dominated by heads at L33+ if the direction is doing real work downstream.\n"
        "\n"
        "**Cross-check against the random-direction table:**\n"
        "- If random steering moves metrics by similar amounts at the same coefficients, the direction isn't binding-specific — it's just generic perturbation.\n"
        "- Random steering should produce **smaller** systematic effects on binding metrics, with no consistent sign.\n"
        "\n"
        "**If c=0 (suppress) doesn't drop binding at all** but amplify works: the direction may encode \"how strongly the model commits to binding\" rather than being load-bearing for binding itself.\n"
        "\n"
        "**If nothing moves at L33:** rerun the direction-build + sweep at `STEER_LAYER = 24` (mid-plateau) and `STEER_LAYER = 40` (late-plateau). Earlier layers (e.g., 8) would be needed to test the compensator-expression hypothesis, but that's a separate experiment."
    ),
]


def main():
    nb = json.loads(NB_PATH.read_text())
    nb["cells"] = BOOTSTRAP + STEERING
    NB_PATH.write_text(json.dumps(nb, indent=1))
    print(f"Rebuilt {NB_PATH} with {len(nb['cells'])} cells "
          f"({len(BOOTSTRAP)} bootstrap + {len(STEERING)} steering).")


if __name__ == "__main__":
    main()
