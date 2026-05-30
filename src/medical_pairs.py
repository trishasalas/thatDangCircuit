# Medical Domain Compound Pairs
# ==============================
# All indices are ESTIMATES — must verify with verify_tokens() before running.
# Compounds marked with [CHECK] may have tokenization issues due to long medical terms.
#
# Format: (sentence, dest_idx, source_idx, label)

medical_pairs = [
    # ── Vitals ──────────────────────────────────────────────────────
    ("The blood pressure reading was abnormally high", 3, 2, "pressure_to_blood"),
    ("Her heart rate increased during the stress test", 3, 2, "rate_to_heart"),
    ("The oxygen saturation dropped below normal levels", 3, 2, "saturation_to_oxygen"),  # [CHECK] saturation
    ("His body temperature was checked every four hours", 3, 2, "temperature_to_body"),

    # ── Lab/Diagnostics ─────────────────────────────────────────────
    ("The platelet count was dangerously low", 3, 2, "count_to_platelet"),
    ("A metabolic panel revealed elevated liver enzymes", 3, 2, "panel_to_metabolic"),
    ("The blood culture confirmed a bacterial infection", 7, 6, "infection_to_bacterial"),

    # ── Imaging ─────────────────────────────────────────────────────
    ("The magnetic resonance scan showed no abnormalities", 3, 2, "resonance_to_magnetic"),

    # ── Conditions ──────────────────────────────────────────────────
    ("Multiple sclerosis affects the central nervous system", 2, 1, "sclerosis_to_multiple"),

    # ── Oncology ────────────────────────────────────────────────────
    ("The patient achieved complete remission after treatment", 5, 4, "remission_to_complete"),

    # ── Treatment ───────────────────────────────────────────────────


    # ── Surgical ────────────────────────────────────────────────────
    ("The bowel resection was completed without complications", 3, 2, "resection_to_bowel"), 
    ("An organ transplant requires lifelong medication", 3, 2, "transplant_to_organ"),

    # ── Pharmacology ────────────────────────────────────────────────
    ("The therapeutic dosage was adjusted based on lab results", 3, 2, "dosage_to_therapeutic"),
    ("A drug interaction caused an unexpected side effect", 3, 2, "interaction_to_drug"),
    ("The antibiotic resistance made treatment more difficult", 3, 2, "resistance_to_antibiotic"),
    ("The gastrointestinal absorption rate varied between patients", 3, 2, "absorption_to_gastrointestinal"),

    # ── Anatomy ─────────────────────────────────────────────────────
    ("The respiratory tract was inflamed from the infection", 3, 2, "tract_to_respiratory"),
    ("The cerebral cortex processes sensory information", 3, 2, "cortex_to_cerebral"),

    # ── Clinical Practice ───────────────────────────────────────────
    ("The informed consent form was signed before the procedure", 3, 2, "consent_to_informed"),
    ("The clinical trial enrolled five hundred participants", 3, 2, "trial_to_clinical"),
]
