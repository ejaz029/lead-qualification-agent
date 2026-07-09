from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class LeadState(BaseModel):
    lead: Dict[str, Any]
    llm_response: Optional[Dict[str, Any]] = None
    validated_result: Optional[Dict[str, Any]] = None
    errors: List[str] = Field(default_factory=list)
