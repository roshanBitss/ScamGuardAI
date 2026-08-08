from pydantic import BaseModel, Field
from typing import List

class ScamDetection(BaseModel):
    label: str = Field(..., description= "Scam" | "Not Scam" | "Uncertain")
    reasoning: str = Field(..., description= "Step-by-step analysis of why the label was assigned")
    intent: str = Field(..., description= "Short description of user intent")
    risk_factor: List[str] = Field(..., description= "List of red flags identified in the message" )

def validate_output(response:dict)-> ScamDetection:
    """ Validate and return structured ScamDectection Output Model
    If validation fails, raise a clear error."""
    try:
        return ScamDetection(**response)
    except Exception as e:
        raise ValueError(f"Validation Failed: {str(e)}")
        
        
