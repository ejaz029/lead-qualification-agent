import logging
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from models import LeadResult
from graph import build_lead_graph
from state import LeadState
from utils import read_json, write_csv, write_json, summarize_results

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


def load_leads(path: Path):
    data = read_json(path)
    if not isinstance(data, list):
        raise ValueError("sample_leads.json must contain a list of lead objects")
    return data


def run_lead_pipeline(graph, lead_data):
    state = LeadState(lead=lead_data)
    compiled = graph.compile()
    result = compiled.invoke(state)
    if isinstance(result, LeadState):
        return result
    return LeadState(**result)


def format_result(state: LeadState) -> dict:
    if state.errors:
        return {
            "name": state.lead.get("name", "<unknown>"),
            "company": state.lead.get("company", "<unknown>"),
            "score": None,
            "tier": None,
            "confidence": None,
            "reason": None,
            "next_action": None,
            "error": "; ".join(state.errors),
        }

    validated = state.validated_result or {}
    return {
        "name": state.lead["name"],
        "company": state.lead["company"],
        "score": validated.get("score"),
        "tier": validated.get("tier"),
        "confidence": validated.get("confidence"),
        "reason": validated.get("reason"),
        "next_action": validated.get("next_action"),
        "error": None,
    }


def main():
    base_dir = Path(__file__).parent
    load_dotenv(base_dir / ".env")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "outputs"))
    output_dir.mkdir(parents=True, exist_ok=True)

    leads = load_leads(base_dir / "sample_leads.json")
    logger.info(f"Loaded {len(leads)} leads")

    graph = build_lead_graph()
    results = []
    start_time = time.perf_counter()

    for index, lead_data in enumerate(leads, start=1):
        logger.info(f"Processing Lead {index}: {lead_data.get('name', '<unknown>')} ...")
        state = run_lead_pipeline(graph, lead_data)
        record = format_result(state)
        results.append(record)
        if record["error"]:
            logger.error(f"  ERROR: {record['error']}")
        else:
            logger.info(f"  Score: {record['score']} | Tier: {record['tier']} | Confidence: {record['confidence']}")

    output_json_path = output_dir / "output.json"
    output_csv_path = output_dir / "output.csv"
    write_json(output_json_path, results)
    write_csv(output_csv_path, results)

    summary = summarize_results([LeadResult(**r) for r in results])
    failed = len(results) - summary["processed_successfully"]
    elapsed = time.perf_counter() - start_time

    print("=====================================")
    print("Lead Qualification Summary")
    print("=====================================")
    print()
    print(f"Processed Successfully : {summary['processed_successfully']}")
    print(f"Failed                 : {failed}")
    print()
    print(f"Hot Leads              : {summary['hot']}")
    print(f"Warm Leads             : {summary['warm']}")
    print(f"Cold Leads             : {summary['cold']}")
    print()
    print(f"Average Score          : {summary['average_score']}")
    print()
    print(f"Execution Time         : {elapsed:.2f} sec")
    print()
    print("Results Saved To")
    print()
    print(output_json_path)
    print(output_csv_path)


if __name__ == "__main__":
    main()
