# US Sales Tax Nexus Checker — Showcase

**Commercial Skill ($12 one-time)** · by Vikram R · [Agensi Listing](https://agensi.io/skills/us-sales-tax-nexus-checker) · [Creator Profile](https://www.agensi.io/creators/agensi-io-creators-vikram-r) · [LinkedIn](https://www.linkedin.com/in/vikram1318) · [GitHub](https://github.com/VIKRAM-1318)

> **Showcase repository:** This public repository documents the architecture, threshold rules, and verified sample output for **US Sales Tax Nexus Checker**. The full commercial package (`SKILL.md`, `main_pipeline.py`, `validate_output.py`, threshold datasets, and templates) is distributed via [Agensi](https://agensi.io/skills/us-sales-tax-nexus-checker).
>
> **NOT TAX ADVICE:** This tool is a screening aid only. Economic-nexus thresholds vary by state and change over time. Verify current rules with each state's Department of Revenue and consult a CPA before registering, collecting, or filing.

---

## Project Overview

US sellers shipping nationwide cross state economic-nexus thresholds silently:
1. **Heterogeneous state tests** — `$100,000` in many states, `$500,000` in California and Texas, and two-part `AND` tests in New York (`$500,000` *and* `100` transactions).
2. **Unannounced threshold crossings** — crossing a 200-transaction or `$100,000` threshold mid-quarter creates an immediate registration obligation.
3. **Near-threshold blind spots** — states at 80%–99% of their threshold can cross on the next large order.

---

## Key Features

- **Deterministic 3-tier classification** — classifies each state as `OVER`, `NEAR` (>= 80% of threshold), or `UNDER`.
- **Multi-rule evaluation** — supports `or`, `and`, and `sales_only` economic-nexus tests.
- **Independent output gate** — `validate_output.py` recomputes threshold math and enforces `Validation passed: 0 errors`.
- **Local-only execution** — stdlib-only Python; no sales data leaves the local machine and no tax-portal credentials are needed.

---

## Architecture

```mermaid
flowchart LR
    A["Sales CSV + Thresholds JSON"] --> B["main_pipeline.py (or / and / sales_only)"]
    B --> C["Classify OVER / NEAR (>=80%) / UNDER"]
    C --> D["Markdown + JSON Report"]
    D --> E["validate_output.py (Independent Math Gate)"]
    E -->|"0 errors"| F["Prioritised DOR Verification List"]
```

---

## Nexus Screening Dashboard Preview

Sample dry-run output on the fictional 8-state dataset (`examples/sample_nexus_summary.json`):

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ US SALES TAX NEXUS CHECKER                              States Checked: 8    │
│ OVER: 4 ($934,250)  |  NEAR: 3  |  UNDER: 1     Total Sales: $2,058,350      │
├───────┬────────┬────────────┬──────────────┬─────────────────────────────────┤
│ State │ Status │ Sales USD  │ Transactions │ Rule / Trigger Note             │
├───────┼────────┼────────────┼──────────────┼─────────────────────────────────┤
│ CA    │ OVER   │ $612,400   │ 318          │ Exceeds $500k sales_only        │
│ WA    │ OVER   │ $121,750   │ 142          │ Exceeds $100k sales_only        │
│ OH    │ OVER   │ $103,900   │  96          │ Exceeds $100k (or 200 tx)       │
│ FL    │ OVER   │  $96,200   │ 210          │ Exceeds 200-tx threshold        │
│ TX    │ NEAR   │ $487,900   │ 220          │ 97.6% of $500k threshold        │
│ NY    │ NEAR   │ $512,300   │  87          │ Sales > $500k; 87/100 tx (AND)  │
│ IL    │ NEAR   │  $82,300   │ 200          │ 82.3% of $100k threshold        │
│ GA    │ UNDER  │  $41,600   │  88          │ Below $100k / 200 tx            │
└───────┴────────┴────────────┴──────────────┴─────────────────────────────────┘
  Validator: Validation passed: 0 errors
```

---

## Repository Structure

```text
us-sales-tax-nexus-checker/
├── README.md                       # Showcase documentation & threshold overview
├── LICENSE.md                      # Commercial-Restricted Notice
├── .gitignore
├── examples/
│   └── sample_nexus_summary.json   # Fictional 8-state nexus screening summary
└── tests/
    └── test_showcase_nexus.py      # Showcase totals & classification tests
```

---

## Quick Start (Full Package)

Once installed from [Agensi](https://agensi.io/skills/us-sales-tax-nexus-checker) (or via `mcp.agensi.io/mcp/auth`):

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.csv --thresholds sample_data/thresholds.json --output /tmp/nexus-out.md
python3 scripts/validate_output.py --markdown /tmp/nexus-out.md --json /tmp/nexus-out.json
```

---

## Testing (Showcase Verification)

```bash
python -m py_compile tests/test_showcase_nexus.py
pytest -v
```

`tests/test_showcase_nexus.py` verifies state totals (`$2,058,350`, `1,361` transactions), OVER-threshold revenue (`$934,250`), and classification counts (`4 OVER`, `3 NEAR`, `1 UNDER`).

---

## Security & Limits

- **Screening aid only:** not tax advice; confirm current state Department of Revenue rules and exclude marketplace-facilitator sales where applicable.
- **Zero external network access:** no live DOR lookups, filing, or registration.

---

## License

Commercial-Restricted Notice — see [LICENSE.md](LICENSE.md).
