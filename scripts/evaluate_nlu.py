"""Check NLU metrics against thresholds to gate CI."""

from __future__ import annotations

import json
import os
from pathlib import Path

REPORT_PATH = Path("reports/nlu_report.json")
MIN_INTENT_F1 = float(os.getenv("MIN_INTENT_F1", 0.9))
MIN_ENTITY_F1 = float(os.getenv("MIN_ENTITY_F1", 0.8))


def load_metrics() -> dict:
    if not REPORT_PATH.exists():
        raise SystemExit("reports/nlu_report.json not found; run scripts/evaluate.sh first")
    with REPORT_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)
    return {
        "intent_f1": data.get("intent_evaluation", {}).get("f1", 0.0),
        "entity_f1": data.get("entity_evaluation", {}).get("f1", 0.0),
    }


def main() -> None:
    metrics = load_metrics()
    print(f"Intent F1: {metrics['intent_f1']:.3f} (min {MIN_INTENT_F1})")
    print(f"Entity F1: {metrics['entity_f1']:.3f} (min {MIN_ENTITY_F1})")

    if metrics["intent_f1"] < MIN_INTENT_F1:
        raise SystemExit("Intent F1 below threshold")
    if metrics["entity_f1"] < MIN_ENTITY_F1:
        raise SystemExit("Entity F1 below threshold")


if __name__ == "__main__":
    main()
