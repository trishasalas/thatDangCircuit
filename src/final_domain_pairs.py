# Final Verified Domain Compound Pairs
# =====================================
# All indices verified against GPT-2 XL tokenizer output.
# 44 compounds total.
#
# Format: (sentence, dest_idx, source_idx, label)
# dest = second word of compound (the token attending)
# source = first word of compound (the token being attended to)

all_domain_pairs = [
    # ── Original 9 ──────────────────────────────────────────────────
    ("My friend uses keyboard interaction to navigate a web site", 5, 4, "interaction_to_keyboard"),
    ("Color contrast is important for people with poor vision", 2, 1, "contrast_to_color"),
    ("Alt text is a written description of an image", 2, 1, "text_to_alt"),
    ("Web pages should have a section heading", 7, 6, "heading_to_section"),
    ("Provide a text alternative for non-text content", 5, 4, "alternative_to_text"),
    ("There should be an audio description for prerecorded video content", 6, 5, "description_to_audio"),
    ("Sign language interpretation should be provided", 2, 1, "language_to_sign"),
    ("You should not rely on sensory characteristics only to convey meaning", 7, 6, "characteristics_to_sensory"),
    ("Input purpose should be determined programmatically", 2, 1, "purpose_to_input"),

    # ── WCAG compounds ──────────────────────────────────────────────
    ("A focus indicator helps users see where they are on the page", 3, 2, "indicator_to_focus"),
    ("The target size must be large enough to activate easily", 3, 2, "size_to_target"),
    ("A touch target should be at least 24 pixels wide", 3, 2, "target_to_touch"),
    ("Any drag movement must have a single pointer alternative", 3, 2, "movement_to_drag"),
    ("The focus appearance should meet minimum contrast requirements", 3, 2, "appearance_to_focus"),
    ("WCAG Guidelines require consistent help so users can find help completing tasks", 6, 5, "help_to_consistent"),
    ("Forms should avoid redundant entry in the same session", 6, 5, "entry_to_redundant"),
    ("Websites need accessible authentication that does not rely on memory", 6, 5, "authentication_to_accessible"),
    ("Text spacing can be adjusted without loss of content", 2, 1, "spacing_to_text"),
    ("A status message should be announced without receiving focus", 3, 2, "message_to_status"),
    ("Error identification must describe the problem in text", 2, 1, "identification_to_error"),
    ("The pointer cancellation feature allows users to abort clicks", 3, 2, "cancellation_to_pointer"),
    ("Character key shortcuts must be remappable by the user", 2, 1, "key_to_character"),

    # ── MDN / ARIA compounds ────────────────────────────────────────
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
    ("Authors should use semantic markup to convey meaning", 6, 5, "markup_to_semantic"),
    ("Focus management is critical for single page applications", 2, 1, "management_to_focus"),
    ("Reading order must match the visual layout of the page", 2, 1, "order_to_reading"),

    # ── Additional accessibility compounds ──────────────────────────
    ("Text formatting should not be the only way to convey meaning", 2, 1, "formatting_to_text"),
    ("Every form field must have a visible label", 3, 2, "field_to_form"),
    ("A landmark region helps users navigate to major sections", 3, 2, "region_to_landmark"),
    ("People with low vision may need larger text and higher contrast", 4, 3, "vision_to_low"),
    ("Users with cognitive disabilities may need simpler language", 4, 3, "disabilities_to_cognitive"),
    ("Universal design benefits all users regardless of ability", 2, 1, "design_to_universal"),
    ("A decorative image should have an empty alt attribute", 3, 2, "image_to_decorative"),
    ("An informative image must have meaningful alt text", 3, 2, "image_to_informative"),
    ("Modern responsive design should maintain accessibility at all sizes", 3, 2, "design_to_responsive"),
]
