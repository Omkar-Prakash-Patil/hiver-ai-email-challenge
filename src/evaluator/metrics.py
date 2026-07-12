"""
Evaluation Metrics and Schema for Hiver AI Email Quality Assessment.
Defines the multi-dimensional Hiver Quality Index (HQI).
"""
from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field
import config

class DimensionScore(BaseModel):
    score: float = Field(..., ge=0.0, le=100.0, description="Score out of 100")
    reasoning: str = Field(..., description="Explanation for the score")
    passed: bool = Field(..., description="Whether this dimension met the threshold")

class TicketEvaluationResult(BaseModel):
    ticket_id: str
    customer_name: str
    subject: str
    ai_reply: str
    reference_reply: str
    
    # 5 Dimension Scores
    faithfulness: DimensionScore
    completeness: DimensionScore
    tone: DimensionScore
    structure: DimensionScore
    semantic_alignment: DimensionScore
    
    # Composite Quality Score
    composite_score: float = Field(..., ge=0.0, le=100.0)
    passed: bool
    hallucination_detected: bool
    missing_concerns: List[str]

class AggregateBenchmarkReport(BaseModel):
    total_tickets: int
    passed_tickets: int
    pass_rate: float
    mean_composite_score: float
    median_composite_score: float
    dimension_averages: Dict[str, float]
    results: List[TicketEvaluationResult]
