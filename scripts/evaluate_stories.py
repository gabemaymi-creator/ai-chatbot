"""Validate story tests and enforce fallback rate thresholds."""

from __future__ import annotations

import json
import os
from pathlib import Path

REPORT_PATH = Path("reports/stories_report.json")
MAX_FAILED_STORIES = int(os.getenv("MAX_FAILED_STORIES", 0))
MAX_FALLBACK_RATE = float(os.getenv("MAX_FALLBACK_RATE", 0.15))


def load_report() -> dict:
    if not REPORT_PATH.exists():
        raise SystemExit("reports/stories_report.json not found; run scripts/evaluate.sh first")
    with REPORT_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def main() -> None:
    report = load_report()
    failed = len(report.get("failed_stories", []))
    fallback_rate = report.get("fallback_rate", 0.0)
    print(f"Failed stories: {failed} (max {MAX_FAILED_STORIES})")
    print(f"Fallback rate: {fallback_rate:.2f} (max {MAX_FALLBACK_RATE})")

    if failed > MAX_FAILED_STORIES:
        raise SystemExit("Too many failed stories")
    if fallback_rate > MAX_FALLBACK_RATE:
        raise SystemExit("Fallback rate above threshold")


if __name__ == "__main__":
    main()
