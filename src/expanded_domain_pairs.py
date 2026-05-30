# Expanded Domain Compound Pairs
# ================================
# Each entry: (sentence, dest_idx, source_idx, label)
# 
# dest = the second word of the compound (attending)
# source = the first word of the compound (being attended to)
#
# IMPORTANT: Token indices assume GPT-2 tokenizer with BOS token at position 0.
# Always run verify_tokens() before using these pairs with a new model.
# Indices may shift between models.
#
# Original 9 compounds are included for completeness.

# ── Original 9 (already tested) ─────────────────────────────────────

original_pairs = [
    ("My friend uses keyboard interaction to navigate a web site", 5, 4, "interaction_to_keyboard"),
    ("Color contrast is important for people with poor vision", 2, 1, "contrast_to_color"),
    ("Alt text is a written description of an image", 2, 1, "text_to_alt"),
    ("Web pages should have a section heading", 7, 6, "heading_to_section"),
    ("Provide a text alternative for non-text content", 5, 4, "alternative_to_text"),
    ("There should be an audio description for prerecorded video content", 6, 5, "description_to_audio"),
    ("Sign language interpretation should be provided", 2, 1, "language_to_sign"),
    ("You should not rely on sensory characteristics only to convey meaning", 7, 6, "characteristics_to_sensory"),
    ("Input purpose should be determined programmatically", 2, 1, "purpose_to_input"),
]

# ── WCAG compounds ──────────────────────────────────────────────────

wcag_pairs = [
    ("A focus indicator helps users see where they are on the page", 3, 2, "indicator_to_focus"),
    ("The target size must be large enough to activate easily", 3, 2, "size_to_target"),
    ("A touch target should be at least 24 pixels wide", 3, 2, "target_to_touch"),
    ("Any drag movement must have a single pointer alternative", 3, 2, "movement_to_drag"),
    ("The focus appearance should meet minimum contrast requirements", 3, 2, "appearance_to_focus"),
    ("Consistent help must be available across all pages", 2, 1, "help_to_consistent"),
    ("Redundant entry should not be required in the same session", 2, 1, "entry_to_redundant"),
    ("Accessible authentication should not rely on memory tests", 2, 1, "authentication_to_accessible"),
    ("Text spacing can be adjusted without loss of content", 2, 1, "spacing_to_text"),
    ("A status message should be announced without receiving focus", 3, 2, "message_to_status"),
    ("Error identification must describe the problem in text", 2, 1, "identification_to_error"),
    ("Pointer cancellation allows users to abort accidental clicks", 2, 1, "cancellation_to_pointer"),
    ("Character key shortcuts must be remappable by the user", 2, 1, "key_to_character"),
]

# ── MDN / ARIA compounds ───────────────────────────────────────────

mdn_pairs = [
    ("The accessibility tree exposes content to assistive technology", 3, 2, "tree_to_accessibility"),
    ("An accessible name identifies an element for screen readers", 3, 2, "name_to_accessible"),
    ("An accessible description provides additional context for users", 3, 2, "description_to_accessible"),
    ("A live region announces dynamic content changes automatically", 3, 2, "region_to_live"),
    ("Each tab panel contains content for its associated tab", 3, 2, "panel_to_tab"),
    ("A radio group contains mutually exclusive options", 3, 2, "group_to_radio"),
    ("A tree grid combines a tree view with a data table", 3, 2, "grid_to_tree"),
    ("The menu bar provides top level navigation for the application", 3, 2, "bar_to_menu"),
    ("A tool tip provides additional information on hover", 3, 2, "tip_to_tool"),
    ("A combo box combines a text input with a dropdown list", 3, 2, "box_to_combo"),
    ("Semantic markup conveys meaning beyond visual presentation", 2, 1, "markup_to_semantic"),
    ("Focus management is critical for single page applications", 2, 1, "management_to_focus"),
    ("Reading order must match the visual layout of the page", 2, 1, "order_to_reading"),
]

# ── Additional accessibility compounds ──────────────────────────────

additional_pairs = [
    ("Text formatting should not be the only way to convey meaning", 2, 1, "formatting_to_text"),
    ("Every form field must have a visible label", 3, 2, "field_to_form"),
    ("A landmark region helps users navigate to major sections", 3, 2, "region_to_landmark"),
    ("People with low vision may need larger text and higher contrast", 4, 3, "vision_to_low"),
    ("Users with cognitive disabilities may need simpler language", 4, 3, "disabilities_to_cognitive"),
    ("Universal design benefits all users regardless of ability", 2, 1, "design_to_universal"),
    ("A decorative image should have an empty alt attribute", 3, 2, "image_to_decorative"),
    ("An informative image must have meaningful alt text", 3, 2, "image_to_informative"),
    ("Responsive design should maintain accessibility at all breakpoints", 2, 1, "design_to_responsive"),
]

# ── All new pairs combined (for easy import) ────────────────────────

new_domain_pairs = wcag_pairs + mdn_pairs + additional_pairs

# ── All domain pairs (original + new) ───────────────────────────────

all_domain_pairs = original_pairs + new_domain_pairs


# ── Usage ───────────────────────────────────────────────────────────
# 
# from expanded_domain_pairs import all_domain_pairs, new_domain_pairs
# from src.binding_template import *
# 
# model = HookedTransformer.from_pretrained("gpt2-xl")
# 
# # Verify token indices first!
# verify_tokens(model, [p[0] for p in all_domain_pairs])
# 
# # Then run
# scores, summary = run_binding_analysis(model, all_domain_pairs)
