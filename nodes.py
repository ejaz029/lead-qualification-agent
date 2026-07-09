import json
from typing import Any, Dict, Optional

from pydantic import ValidationError

from llm import evaluate_lead
from models import LLMLeadResponse
from state import LeadState
from utils import compute_tier, normalize_budget, validate_lead_payload


def load_lead(state: LeadState) -> LeadState:
    return state


def validate_lead(state: LeadState) -> LeadState:
    errors = validate_lead_payload(state.lead)
    if errors:
        state.errors.extend(errors)
    else:
        state.lead["budget"] = normalize_budget(str(state.lead["budget"]))
    return state


def evaluate_lead_node(state: LeadState) -> LeadState:
    if state.errors:
        return state

    raw_response = evaluate_lead(state.lead)
    state.llm_response = {"raw": raw_response}
    return state


import re


def parse_response(state: LeadState) -> LeadState:
    if state.errors or not state.llm_response:
        return state

    raw_text = state.llm_response.get("raw", "")
    parsed: Optional[Dict[str, Any]] = None
    json_block = re.search(r"\{.*\}", raw_text, re.DOTALL)
    if not json_block:
        state.errors.append("LLM did not return valid JSON")
        return state

    try:
        parsed = json.loads(json_block.group())
    except json.JSONDecodeError:
        state.errors.append("LLM did not return valid JSON")
        return state

    if parsed is None:
        state.errors.append("LLM response could not be parsed")
        return state

    try:
        response = LLMLeadResponse(**parsed)
        state.validated_result = response.model_dump()
    except ValidationError as exc:
        state.errors.append(f"LLM response validation failed: {exc}")
    return state


def compute_tier_node(state: LeadState) -> LeadState:
    if state.errors or not state.validated_result:
        return state

    tier = compute_tier(state.validated_result["score"])
    state.validated_result["tier"] = tier
    return state
