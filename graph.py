from langgraph.graph.state import StateGraph

from nodes import compute_tier_node, evaluate_lead_node, load_lead, parse_response, validate_lead
from state import LeadState


def build_lead_graph() -> StateGraph:
    graph = StateGraph(LeadState)
    graph.add_sequence([
        ("load_lead", load_lead),
        ("validate_lead", validate_lead),
        ("evaluate_lead", evaluate_lead_node),
        ("parse_response", parse_response),
        ("compute_tier", compute_tier_node),
    ])
    graph.set_entry_point("load_lead")
    graph.set_finish_point("compute_tier")
    return graph
