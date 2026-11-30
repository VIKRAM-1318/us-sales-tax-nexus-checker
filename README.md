# US Sales Tax Nexus Checker

**$12 one-time** · by Vikram R · [Agensi](https://agensi.io/skills/us-sales-tax-nexus-checker) · [Agensi creator profile](https://www.agensi.io/creators/agensi-io-creators-vikram-r) · [LinkedIn](https://www.linkedin.com/in/vikram1318) · [GitHub](https://github.com/VIKRAM-1318)

Check a US seller's sales by state against economic-nexus thresholds — and get a state-by-state table (over / near / under) plus a prioritised action list, so you know which states to verify with the Department of Revenue first.

> **NOT TAX ADVICE:** this skill is a screening aid only. Thresholds differ by state and change over time. Verify the current rule with each state's Department of Revenue before registering, collecting, or filing, and have a CPA or tax professional review the result.

> **Install via Agensi MCP:** connect at `mcp.agensi.io/mcp/auth`, then install `us-sales-tax-nexus-checker` from the Agensi marketplace.

## The problem

A seller shipping nationwide crosses nexus thresholds state by state, silently:

1. **Different thresholds per state** — $100,000 in most states, $500,000 in California and Texas, and New York's two-part test ($500,000 *and* 100 transactions) means high sales alone don't trigger it.
2. **No warning when you cross** — nobody emails you when your 201st transaction into Florida or your $100,001st dollar into Washington creates an obligation.
3. **Near-threshold states are the trap** — a state at 97% of its threshold will cross on your next big order, and by the time you check quarterly it's already crossed.

## Architecture

Script-first, stdlib-only, no connection:

```text
sales CSV + thresholds JSON ──▶ main_pipeline.py ──▶ state table (Markdown + JSON)
                                                        │
                                                        ▼
                                                  validate_output.py
                                                  (schema · threshold math · counts · disclaimer)
                                                        │
                                                        ▼
                                                  report + prioritised actions
```

- `scripts/main_pipeline.py` — deterministic classification per state (OVER / NEAR within 80% / UNDER), handling `or`, `and`, and `sales_only` test types; CLI with `--input`, `--thresholds`, `--output`, `--json`.
- `scripts/validate_output.py` — re-computes the threshold math independently and gates the report; must print `Validation passed: 0 errors` before delivery.
- Thresholds file covers 8 states (CA, TX, NY, FL, WA, IL, GA, OH), each with a "verify with the state DOR" note.
- No sales data leaves your machine. No credentials. No filing, no registration — a screening check, not a filing tool.

## What's included

```text
├── SKILL.md                        # Gated multi-stage workflow, [ASSUMPTION] discipline
├── README.md
├── CHANGELOG.md
├── LICENSE                         # Commercial-Restricted Notice (paid skill)
├── requirements.txt                # Stdlib only — no third-party deps
├── scripts/
│   ├── main_pipeline.py
│   └── validate_output.py
├── references/
│   ├── decision_matrix.md          # Senior heuristics / trade-off rules
│   └── failure_modes.md            # Common traps & recovery
├── templates/
│   └── output_template.md
└── sample_data/
    ├── sample_input.csv            # Fictional sample sales (8 states)
    ├── thresholds.json             # Thresholds for the 8 sample states
    └── expected_output.md          # Verified dry-run output
```

## Quick start

```bash
# 1. Install via Agensi MCP (mcp.agensi.io/mcp/auth), or clone this repo
# 2. Run the check on the fictional sample
python3 scripts/main_pipeline.py --input sample_data/sample_input.csv --thresholds sample_data/thresholds.json --output /tmp/nexus-out.md

# 3. Validate the output (must report 0 errors)
python3 scripts/validate_output.py --markdown /tmp/nexus-out.md --json /tmp/nexus-out.json

# 4. Check your own sales: export them to a CSV with
#    state, sales_usd, transactions columns (direct sales only),
#    add a thresholds JSON for your states, and pass both as --input / --thresholds
```

## Verified sample output

Real dry run on the fictional 8-state sample ($2,058,350 total sales, 1,361 transactions), 2026-11-30:

```text
States checked: 8
OVER threshold: 4 | NEAR threshold: 3 | UNDER threshold: 1
Total sales: $2,058,350 | Total transactions: 1,361
Sales in OVER-threshold states: $934,250
CA: OVER — $612,400 sales, 318 transactions
WA: OVER — $121,750 sales, 142 transactions
OH: OVER — $103,900 sales, 96 transactions
FL: OVER — $96,200 sales, 210 transactions (200-transaction test)
TX: NEAR — $487,900 sales (97.6% of the $500,000 threshold)
NY: NEAR — $512,300 sales but only 87 of the 100 transactions the AND test needs
IL: NEAR — $82,300 sales (82.3% of the $100,000 threshold)
GA: UNDER — $41,600 sales, 88 transactions
```

Validator result: `Validation passed: 0 errors`. The headline finding: 4 of 8 states are already over, and $934,250 of the seller's $2,058,350 in sales sits in those states — with Texas one big order away at 97.6% of its threshold. Full report: `sample_data/expected_output.md`.

## Pricing & support

**$12 one-time** — Commercial-Restricted Notice. Get it on Agensi: https://agensi.io/skills/us-sales-tax-nexus-checker

Questions or issues: open an issue on GitHub, or reach Vikram via [LinkedIn](https://www.linkedin.com/in/vikram1318).

## Limits

- **Not tax advice.** Thresholds differ by state and change. Verify the current rule with each state's Department of Revenue and have a CPA review before registering, collecting, or filing.
- The thresholds file covers only the 8 sample states. Add your own states with their current rules.
- Sales figures must be direct sales only — marketplace-facilitator sales are usually collected by the marketplace itself.
- No live lookup of current thresholds, no filing, no registration. Sample data is fictional.
