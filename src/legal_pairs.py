# Legal Domain Compound Pairs
# ============================
# All indices are ESTIMATES — must verify with verify_tokens() before running.
# Latin terms and long legal words marked with [CHECK] for tokenization issues.
#
# Format: (sentence, dest_idx, source_idx, label)

legal_pairs = [
    # ── Constitutional ──────────────────────────────────────────────
    ("The due process clause protects individual rights", 3, 2, "process_to_due"),
    ("The equal protection argument was central to the case", 3, 2, "protection_to_equal"),
    ("The commerce clause limits state regulatory power", 3, 2, "clause_to_commerce"),
    ("The fifth amendment protects against self incrimination", 3, 2, "amendment_to_fifth"),
    ("The free speech doctrine applies to public forums", 3, 2, "speech_to_free"),

    # ── Doctrine ────────────────────────────────────────────────────
    ("The stare decisis principle guides judicial decisions", 3, 2, "decisis_to_stare"),  # [CHECK] decisis
    ("A habeas corpus petition challenged the detention", 3, 2, "corpus_to_habeas"),
    ("The ipso facto clause was deemed unenforceable", 3, 2, "facto_to_ipso"),
    ("The prima facie case was established by the evidence", 3, 2, "facie_to_prima"),
    ("The res judicata rule prevented the second lawsuit", 3, 2, "judicata_to_res"),  # [CHECK] judicata

    # ── Tort ────────────────────────────────────────────────────────
    ("The strict liability standard applied to the manufacturer", 3, 2, "liability_to_strict"),
    ("The contributory negligence defense reduced the damages", 3, 2, "negligence_to_contributory"),  # [CHECK] contributory
    ("The punitive damages award exceeded ten million dollars", 3, 2, "damages_to_punitive"),
    ("The fiduciary duty required acting in the client's interest", 3, 2, "duty_to_fiduciary"),  # [CHECK] fiduciary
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
    ("The arbitration clause required disputes be settled privately", 3, 2, "clause_to_arbitration"),  # [CHECK] arbitration
    ("The specific performance remedy was granted by the court", 3, 2, "performance_to_specific"),
    ("The promissory estoppel claim was based on reliance", 3, 2, "estoppel_to_promissory"),  # [CHECK] estoppel

    # ── Procedure ───────────────────────────────────────────────────
    ("The preliminary injunction halted construction immediately", 3, 2, "injunction_to_preliminary"),
    ("The oral deposition lasted more than six hours", 3, 2, "deposition_to_oral"),
    ("The personal jurisdiction question was raised early", 3, 2, "jurisdiction_to_personal"),
    ("The electronic discovery process produced thousands of documents", 3, 2, "discovery_to_electronic"),
    ("A summary motion was filed to dismiss the case", 3, 2, "motion_to_summary"),
    ("The proper venue for the trial was disputed", 3, 2, "venue_to_proper"),

    # ── IP/Corporate ────────────────────────────────────────────────
    ("The patent infringement suit was filed in federal court", 3, 2, "infringement_to_patent"),
    ("The trademark dilution claim involved a famous brand", 3, 2, "dilution_to_trademark"),
    ("The articles incorporation were filed with the state", 3, 2, "incorporation_to_articles"),  # [CHECK] incorporation
    ("The hostile merger attempt was blocked by the board", 3, 2, "merger_to_hostile"),

    # ── Property ────────────────────────────────────────────────────
    ("The prescriptive easement was established through long use", 3, 2, "easement_to_prescriptive"),  # [CHECK] prescriptive
    ("The mechanic lien was placed on the property", 3, 2, "lien_to_mechanic"),
    ("The marketable title requirement was a condition of sale", 3, 2, "title_to_marketable"),
    ("The holdover tenant refused to vacate the apartment", 3, 2, "tenant_to_holdover"),  # [CHECK] holdover

    # ── Statutory ───────────────────────────────────────────────────
    ("The statute limitations period had already expired", 3, 2, "limitations_to_statute"),
    ("The legal standing requirement must be met before filing", 3, 2, "standing_to_legal"),
    ("The binding precedent from the higher court controlled", 3, 2, "precedent_to_binding"),
    ("The judicial review process examined the agency decision", 3, 2, "review_to_judicial"),
]
