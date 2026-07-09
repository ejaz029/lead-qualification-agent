import os
import json
from typing import Any, Dict

from langchain_groq import ChatGroq
from prompts import EVALUATION_PROMPT


def get_groq_client() -> ChatGroq:
    api_key = os.environ.get("GROQ_API_KEY")
    model_name = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile")
    if not api_key:
        raise EnvironmentError("GROQ_API_KEY is not set in the environment")

    return ChatGroq(api_key=api_key, model=model_name, temperature=0.0)


def evaluate_lead(lead: Dict[str, Any]) -> str:
    text = EVALUATION_PROMPT.format(lead=json.dumps(lead, indent=2))
    client = get_groq_client()
    response = client.invoke([
        ("system", "You are a business lead qualification assistant."),
        ("human", text),
    ])

    if hasattr(response, "content"):
        return response.content
    if hasattr(response, "text"):
        return response.text
    return str(response)
