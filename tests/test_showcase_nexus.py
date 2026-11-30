"""Verification tests for the US Sales Tax Nexus Checker showcase summary."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_required_showcase_files_present() -> None:
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "LICENSE.md").is_file()
    assert (ROOT / ".gitignore").is_file()


def test_sample_nexus_summary_totals() -> None:
    data = json.loads((ROOT / "examples" / "sample_nexus_summary.json").read_text(encoding="utf-8"))
    states = data["states"]
    assert len(states) == 8
    assert sum(s["sales_usd"] for s in states) == data["total_sales_usd"]
    assert sum(s["transactions"] for s in states) == data["total_transactions"]

    over = [s for s in states if s["status"] == "OVER"]
    near = [s for s in states if s["status"] == "NEAR"]
    under = [s for s in states if s["status"] == "UNDER"]
    assert len(over) == 4
    assert len(near) == 3
    assert len(under) == 1
    assert sum(s["sales_usd"] for s in over) == data["over_threshold_sales_usd"]
