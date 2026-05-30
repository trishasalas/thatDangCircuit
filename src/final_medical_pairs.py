# Final Medical Domain Compound Pairs
# =====================================
# 44 compounds total.
# VERIFY with verify_tokens() before running.
#
# Format: (sentence, dest_idx, source_idx, label)

medical_pairs = [
    # ── Vitals ──────────────────────────────────────────────────────
    ("The blood pressure reading was abnormally high", 3, 2, "pressure_to_blood"),
    ("Her heart rate increased during the stress test", 3, 2, "rate_to_heart"),
    ("The oxygen saturation dropped below normal levels", 3, 2, "saturation_to_oxygen"),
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

    # ── Replacements (common medical terms, clean tokenization) ─────
    ("The nerve damage caused numbness in her left hand", 3, 2, "damage_to_nerve"),
    ("The chest pain started suddenly after dinner", 3, 2, "pain_to_chest"),
    ("The bone marrow sample was sent to the lab", 3, 2, "marrow_to_bone"),
    ("The brain stem controls breathing and heart rate", 3, 2, "stem_to_brain"),
    ("The birth defect was detected during the ultrasound", 3, 2, "defect_to_birth"),
    ("The wound care protocol was followed precisely", 3, 2, "care_to_wound"),
    ("The pain management plan included physical therapy", 3, 2, "management_to_pain"),
    ("The blood clot was discovered during a routine scan", 3, 2, "clot_to_blood"),
    ("The tumor growth was monitored every three months", 3, 2, "growth_to_tumor"),
    ("The joint replacement surgery was scheduled for Monday", 3, 2, "replacement_to_joint"),
    ("The immune response was stronger than expected", 3, 2, "response_to_immune"),
    ("The viral infection spread through the entire ward", 3, 2, "infection_to_viral"),
    ("The chronic pain affected her ability to work", 3, 2, "pain_to_chronic"),
    ("The mental health evaluation was completed this morning", 3, 2, "health_to_mental"),
    ("The spinal cord injury required emergency surgery", 3, 2, "cord_to_spinal"),
    ("The scar tissue formed around the surgical site", 3, 2, "tissue_to_scar"),
    ("The fluid retention caused swelling in both legs", 3, 2, "retention_to_fluid"),
    ("The sleep apnea diagnosis explained his constant fatigue", 3, 2, "apnea_to_sleep"),
    ("The muscle spasm lasted for several painful minutes", 3, 2, "spasm_to_muscle"),
    ("The breast cancer screening is recommended annually", 3, 2, "cancer_to_breast"),
    ("The lung cancer diagnosis came as a complete shock", 3, 2, "cancer_to_lung"),
    ("The skin graft healed well after the procedure", 3, 2, "graft_to_skin"),
    ("The stem cell therapy showed promising early results", 3, 2, "cell_to_stem"),
    ("The side effect was reported by several patients", 3, 2, "effect_to_side"),
]
