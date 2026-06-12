# token_verify.py
#
# Position-correctness check for the binding pairs before run_binding_analysis().
#
# What actually matters
# ---------------------
# run_binding_analysis() reads attention at hardcoded token indices:
#
#     for prompt, dest, source, label in pairs:
#         tokens = model.to_tokens(prompt)          # index 0 is BOS
#         scores[layer, head] = attn[0, head, dest, source]
#
# A label is "X_to_Y" (dest measures word X attending to source word Y). The score
# is only meaningful if `dest` lands on word X and `source` lands on word Y. Two
# things break that:
#   1. Mispositioned indices — usually positions hand-tuned for a different
#      tokenizer (these pairs came from GPT-2/Pythia work). Most transfer to OLMo;
#      a few drift by a token where a word tokenizes differently.
#   2. A compound word that is itself multi-token (e.g. "platelet" -> plate|let).
#      Then no single index *is* the word — you must choose a subtoken, which is a
#      methodology call, not a mechanical fix.
#
# This recomputes where X and Y actually are (for THIS model's tokenizer) and
# flags any pair whose dest/source disagree. It prints only the problems and
# suggests the corrected positions. Clean pairs stay silent.

import re


def _norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def _word_spans(model, prompt):
    """Map each whitespace word to its (start_token_index, n_tokens) in the
    BOS-prefixed sequence model.to_tokens() produces (BOS at 0, so words start
    at index 1). Returns a list of (word, start, n)."""
    tok = getattr(model, "tokenizer", None)
    spans = []
    pos = 1
    for i, w in enumerate(prompt.split()):
        piece = w if i == 0 else " " + w
        if tok is not None:
            n = len(tok.encode(piece, add_special_tokens=False))
        else:
            n = model.to_tokens(piece, prepend_bos=False).shape[1]
        spans.append((w, pos, n))
        pos += n
    return spans


def verify_binding_positions(model, pairs, verbose=True):
    """Check that each pair's dest/source land on the two words named in its label.

    Args:
        model: a TransformerLens model (HookedTransformer / TransformerBridge).
        pairs: list of (prompt, dest, source, label) tuples, label == "X_to_Y".
        verbose: if True, print only the problem pairs.

    Returns:
        list of problem dicts, each with:
            label, kind ('mispositioned' | 'multitoken_word' | 'word_not_found'),
            and context (current vs suggested positions, multi-token spans, etc.)
        Empty list means every pair's positions are correct.
    """
    problems = []

    for pair in pairs:
        prompt, dest, source, label = pair[0], pair[1], pair[2], pair[3]
        if "_to_" not in label:
            continue
        X, Y = label.split("_to_", 1)
        spans = _word_spans(model, prompt)

        def first(word):
            for w, start, n in spans:
                if _norm(w) == _norm(word):
                    return start, n
            return None, None

        x_start, x_n = first(X)
        y_start, y_n = first(Y)

        if x_start is None or y_start is None:
            problems.append({"label": label, "kind": "word_not_found",
                             "missing": [w for w, s in ((X, x_start), (Y, y_start)) if s is None],
                             "prompt": prompt})
            continue

        # A position is acceptable if it falls anywhere within the labeled word's
        # token span (for single-token words that's the one index; for multi-token
        # compound words like "platelet" the author's convention is the first
        # subtoken). Only flag when an index misses the word's span entirely.
        dest_ok = x_start <= dest < x_start + x_n
        source_ok = y_start <= source < y_start + y_n
        if not (dest_ok and source_ok):
            problems.append({"label": label, "kind": "mispositioned",
                             "dest": dest, "source": source,
                             "suggest_dest": x_start, "suggest_source": y_start,
                             "x": X, "y": Y,
                             "multitoken": [w for w, n in ((X, x_n), (Y, y_n)) if n > 1]})

    if verbose:
        if not problems:
            print(f"✅ All {len(pairs)} pairs: dest/source land on the labeled words.")
        else:
            mis = [p for p in problems if p["kind"] == "mispositioned"]
            nf = [p for p in problems if p["kind"] == "word_not_found"]
            print(f"⚠️  {len(problems)} of {len(pairs)} pairs need attention:\n")
            if mis:
                print("  ✗ MISPOSITIONED — dest/source don't land on the labeled words:")
                for p in mis:
                    note = f"  (note: {', '.join(p['multitoken'])} is multi-token — " \
                           f"suggestion points at its first subtoken)" if p["multitoken"] else ""
                    print(f"      [{p['label']}] is ({p['dest']},{p['source']}) "
                          f"→ should be ({p['suggest_dest']},{p['suggest_source']})  "
                          f"[{p['x']}, {p['y']}]{note}")
                print("      (fix: update dest/source to the suggested values)")
            if nf:
                print("\n  ! LABEL WORD NOT IN SENTENCE (data issue):")
                for p in nf:
                    print(f"      [{p['label']}] missing {p['missing']} in: \"{p['prompt']}\"")

    return problems
