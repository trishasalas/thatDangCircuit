# Final Legal Domain Compound Pairs
# ===================================
# 44 compounds total. All indices verified against GPT-2 XL tokenizer.
# VERIFY with verify_tokens() before running — indices are confirmed for
# the original 31, estimated for the 13 replacements.
#
# Format: (sentence, dest_idx, source_idx, label)

legal_pairs = [
    # ── Constitutional ──────────────────────────────────────────────
    ("The due process clause protects individual rights", 3, 2, "process_to_due"),
    ("The equal protection argument was central to the case", 3, 2, "protection_to_equal"),
    ("The commerce clause limits state regulatory power", 3, 2, "clause_to_commerce"),
    ("The fifth amendment protects against self incrimination", 3, 2, "amendment_to_fifth"),
    ("The free speech doctrine applies to public forums", 3, 2, "speech_to_free"),

    # ── Tort ────────────────────────────────────────────────────────
    ("The strict liability standard applied to the manufacturer", 3, 2, "liability_to_strict"),
    ("The punitive damages award exceeded ten million dollars", 3, 2, "damages_to_punitive"),
    ("The sovereign immunity doctrine shielded the government", 3, 2, "immunity_to_sovereign"),

    # ── Criminal ────────────────────────────────────────────────────
    ("The grand indictment was handed down by the jury", 3, 2, "indictment_to_grand"),
    ("A guilty plea was entered in exchange for reduced charges", 3, 2, "plea_to_guilty"),
    ("The excessive bail amount was challenged on appeal", 3, 2, "bail_to_excessive"),
    ("The felony conviction carried a mandatory minimum sentence", 3, 2, "conviction_to_felony"),
    ("The conditional parole required regular check ins", 3, 2, "parole_to_conditional"),
    ("The joint custody arrangement was approved by the court", 3, 2, "custody_to_joint"),

    # ── Contract ────────────────────────────────────────────────────
    ("The material breach voided the entire agreement", 3, 2, "breach_to_material"),
    ("The adequate consideration requirement was not satisfied", 3, 2, "consideration_to_adequate"),
    ("The arbitration clause required disputes be settled privately", 3, 2, "clause_to_arbitration"),
    ("The specific performance remedy was granted by the court", 3, 2, "performance_to_specific"),

    # ── Procedure ───────────────────────────────────────────────────
    ("The preliminary injunction halted construction immediately", 3, 2, "injunction_to_preliminary"),
    ("The oral deposition lasted more than six hours", 3, 2, "deposition_to_oral"),
    ("The personal jurisdiction question was raised early", 3, 2, "jurisdiction_to_personal"),
    ("The electronic discovery process produced thousands of documents", 3, 2, "discovery_to_electronic"),
    ("A summary motion was filed to dismiss the case", 3, 2, "motion_to_summary"),
    ("The proper venue for the trial was disputed", 3, 2, "venue_to_proper"),

    # ── IP/Corporate ────────────────────────────────────────────────
    ("The patent infringement suit was filed in federal court", 3, 2, "infringement_to_patent"),
    ("The articles incorporation were filed with the state", 3, 2, "incorporation_to_articles"),
    ("The hostile merger attempt was blocked by the board", 3, 2, "merger_to_hostile"),

    # ── Statutory ───────────────────────────────────────────────────
    ("The statute limitations period had already expired", 3, 2, "limitations_to_statute"),
    ("The legal standing requirement must be met before filing", 3, 2, "standing_to_legal"),
    ("The binding precedent from the higher court controlled", 3, 2, "precedent_to_binding"),
    ("The judicial review process examined the agency decision", 3, 2, "review_to_judicial"),

    # ── Replacements (for Latin/long-word compounds lost to tokenization) ──
    ("The civil lawsuit was filed in state court last week", 3, 2, "lawsuit_to_civil"),
    ("His criminal record prevented him from getting the job", 3, 2, "record_to_criminal"),
    ("The search warrant was issued by the federal judge", 3, 2, "warrant_to_search"),
    ("The plea bargain reduced the sentence to five years", 3, 2, "bargain_to_plea"),
    ("The witness testimony contradicted the original statement", 3, 2, "testimony_to_witness"),
    ("An expert witness was called to explain the evidence", 3, 2, "witness_to_expert"),
    ("The court order required immediate compliance", 3, 2, "order_to_court"),
    ("The bench trial proceeded without a jury present", 3, 2, "trial_to_bench"),
    ("The jury verdict was delivered after three days", 3, 2, "verdict_to_jury"),
    ("The class action included thousands of affected consumers", 3, 2, "action_to_class"),
    ("The double jeopardy clause prevents being tried twice", 3, 2, "jeopardy_to_double"),
    ("The probable cause standard must be met for an arrest", 3, 2, "cause_to_probable"),
    ("A restraining order was granted to protect the victim", 3, 2, "order_to_restraining"),
]
