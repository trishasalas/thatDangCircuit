# Finance Domain Compound Pairs
# ==============================
# All indices are ESTIMATES — must verify with verify_tokens() before running.
# Compounds marked with [CHECK] may have tokenization issues.
#
# Format: (sentence, dest_idx, source_idx, label)

finance_pairs = [
    # ── Accounting ──────────────────────────────────────────────────
    ("The cash flow statement showed positive operating results", 3, 2, "flow_to_cash"),
    ("The balance sheet reflected total assets and liabilities", 3, 2, "sheet_to_balance"),
    ("Each journal entry must have equal debits and credits", 3, 2, "entry_to_journal"),
    ("The accounts receivable balance increased this quarter", 3, 2, "receivable_to_accounts"),
    ("The accelerated depreciation method reduced taxable income", 3, 2, "depreciation_to_accelerated"),
    ("The impairment goodwill charge reduced reported earnings", 3, 2, "goodwill_to_impairment"),  # [CHECK] impairment
    ("The amortization schedule showed declining payments over time", 3, 2, "schedule_to_amortization"),  # [CHECK] amortization

    # ── Fixed Income ────────────────────────────────────────────────
    ("The yield maturity calculation determined the bond value", 3, 2, "maturity_to_yield"),
    ("The bond coupon payment arrives every six months", 3, 2, "coupon_to_bond"),
    ("The credit spread widened during the market downturn", 3, 2, "spread_to_credit"),
    ("The modified duration measure estimates interest rate risk", 3, 2, "duration_to_modified"),

    # ── Derivatives ─────────────────────────────────────────────────
    ("An interest swap exchanges fixed for floating payments", 3, 2, "swap_to_interest"),
    ("A call option gives the right to buy at a set price", 3, 2, "option_to_call"),
    ("The commodity futures contract expires next month", 3, 2, "futures_to_commodity"),
    ("A currency hedge protects against exchange rate movements", 3, 2, "hedge_to_currency"),
    ("The implied volatility rose sharply before the announcement", 3, 2, "volatility_to_implied"),
    ("A zero collar strategy caps both gains and losses", 3, 2, "collar_to_zero"),

    # ── Equities ────────────────────────────────────────────────────
    ("The market capitalization exceeded one trillion dollars", 3, 2, "capitalization_to_market"),  # [CHECK] capitalization
    ("The diluted earnings per share declined this quarter", 3, 2, "earnings_to_diluted"),
    ("The price ratio suggested the stock was overvalued", 3, 2, "ratio_to_price"),
    ("The preferred dividend was paid before common shareholders", 3, 2, "dividend_to_preferred"),
    ("The share buyback program reduced outstanding stock", 3, 2, "buyback_to_share"),

    # ── Corporate Finance ───────────────────────────────────────────
    ("The financial leverage ratio exceeded industry standards", 3, 2, "leverage_to_financial"),
    ("The debt covenant restricted additional borrowing", 3, 2, "covenant_to_debt"),
    ("The capital structure included both equity and debt", 3, 2, "structure_to_capital"),
    ("The leveraged acquisition was funded primarily with debt", 3, 2, "acquisition_to_leveraged"),
    ("The due diligence review uncovered several risk factors", 3, 2, "diligence_to_due"),
    ("The public offering raised two billion in new capital", 3, 2, "offering_to_public"),

    # ── Markets ─────────────────────────────────────────────────────
    ("The market liquidity dried up during the crisis", 3, 2, "liquidity_to_market"),
    ("The statistical arbitrage strategy exploited pricing gaps", 3, 2, "arbitrage_to_statistical"),  # [CHECK] arbitrage
    ("The trade settlement occurs two days after execution", 3, 2, "settlement_to_trade"),
    ("The central clearing house guaranteed all transactions", 3, 2, "clearing_to_central"),
    ("The maintenance margin requirement triggered a call", 3, 2, "margin_to_maintenance"),

    # ── Banking/Regulation ──────────────────────────────────────────
    ("The regulatory compliance department reviewed the filing", 3, 2, "compliance_to_regulatory"),
    ("The fractional reserve system creates money through lending", 3, 2, "reserve_to_fractional"),
    ("The capital adequacy ratio must meet minimum standards", 3, 2, "adequacy_to_capital"),
    ("The money laundering investigation lasted several years", 3, 2, "laundering_to_money"),
    ("The insurance underwriting process assessed the risk profile", 3, 2, "underwriting_to_insurance"),

    # ── Portfolio/Risk ──────────────────────────────────────────────
    ("The asset allocation strategy balanced growth and income", 3, 2, "allocation_to_asset"),
    ("The portfolio diversification reduced overall risk exposure", 3, 2, "diversification_to_portfolio"),  # [CHECK] diversification
    ("The counterparty exposure limit was exceeded last week", 3, 2, "exposure_to_counterparty"),  # [CHECK] counterparty
    ("The systemic risk assessment flagged several vulnerabilities", 3, 2, "risk_to_systemic"),
    ("The stress test revealed weakness in the loan portfolio", 3, 2, "test_to_stress"),
    ("The credit default probability increased dramatically", 3, 2, "default_to_credit"),
]
