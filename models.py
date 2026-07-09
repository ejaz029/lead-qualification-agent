from typing import Literal, Optional

from pydantic import BaseModel, Field, model_validator


class LeadInput(BaseModel):
    name: str = Field(..., min_length=1)
    company: str = Field(..., min_length=1)
    role: str = Field(..., min_length=1)
    company_size: int = Field(..., gt=0)
    budget: Literal["Low", "Medium", "High"]
    interest: str = Field(..., min_length=1)
    notes: Optional[str] = Field("")


class LLMLeadResponse(BaseModel):
    score: int = Field(..., ge=0, le=100)
    reason: str = Field(..., min_length=1)
    next_action: str = Field(..., min_length=1)
    confidence: float = Field(..., ge=0.0, le=1.0)


class LeadResult(BaseModel):
    name: str
    company: str
    score: Optional[int]
    tier: Optional[Literal["Hot", "Warm", "Cold"]]
    confidence: Optional[float]
    reason: Optional[str]
    next_action: Optional[str]
    error: Optional[str] = None

    @model_validator(mode="after")
    def validate_score_tier(cls, values):
        score = values.score
        tier = values.tier
        if score is None or tier is None:
            return values

        if score >= 90 and tier != "Hot":
            raise ValueError("Score implies Hot tier")
        if 70 <= score < 90 and tier != "Warm":
            raise ValueError("Score implies Warm tier")
        if score < 70 and tier != "Cold":
            raise ValueError("Score implies Cold tier")
        return values
