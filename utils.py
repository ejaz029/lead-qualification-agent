import csv
import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from models import LeadResult

VALID_BUDGETS = {"Low", "Medium", "High"}


def normalize_budget(value: str) -> str:
    return value.strip().title()


def compute_tier(score: int) -> str:
    if score >= 90:
        return "Hot"
    if score >= 70:
        return "Warm"
    return "Cold"


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def write_csv(path: Path, records: Iterable[Dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    records = list(records)
    if not records:
        return
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0].keys()))
        writer.writeheader()
        writer.writerows(records)


def summarize_results(results: List[LeadResult]) -> Dict[str, Any]:
    tiers = {"Hot": 0, "Warm": 0, "Cold": 0}
    total_score = 0
    count = 0
    for result in results:
        if result.error or result.tier is None:
            continue
        tiers[result.tier] += 1
        total_score += result.score or 0
        count += 1
    average_score = round(total_score / count, 1) if count else 0.0
    processed_successfully = sum(1 for result in results if not result.error and result.tier is not None)
    return {
        "total_leads": len(results),
        "processed_successfully": processed_successfully,
        "hot": tiers["Hot"],
        "warm": tiers["Warm"],
        "cold": tiers["Cold"],
        "average_score": average_score,
    }


def validate_lead_payload(payload: Dict[str, Any]) -> List[str]:
    errors: List[str] = []
    if not payload.get("name") or not str(payload["name"]).strip():
        errors.append("name is required and cannot be empty")
    if not payload.get("company") or not str(payload["company"]).strip():
        errors.append("company is required and cannot be empty")
    if not payload.get("role") or not str(payload["role"]).strip():
        errors.append("role is required and cannot be empty")
    if payload.get("company_size") is None:
        errors.append("company_size is required")
    else:
        try:
            size = int(payload["company_size"])
            if size <= 0:
                errors.append("company_size must be greater than 0")
        except (TypeError, ValueError):
            errors.append("company_size must be an integer")
    if not payload.get("budget"):
        errors.append("budget is required")
    else:
        if normalize_budget(str(payload["budget"])) not in VALID_BUDGETS:
            errors.append("budget must be one of Low, Medium, High")
    if not payload.get("interest") or not str(payload["interest"]).strip():
        errors.append("interest is required and cannot be empty")
    return errors
