from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/escalate", tags=["Human Support Escalation"])

fake_escalations_db = []
next_escalation_id = 1

class EscalationRequest(BaseModel):
    customer_name: str
    query: str
    reason: str

@router.post("/", summary="Escalate query to human support")
def escalate_to_human(escalation: EscalationRequest):
    global next_escalation_id

    new_escalation = {
        "escalation_id": next_escalation_id,
        "customer_name": escalation.customer_name,
        "query": escalation.query,
        "reason": escalation.reason,
        "status": "Pending human review"
    }

    fake_escalations_db.append(new_escalation)
    next_escalation_id += 1

    return new_escalation

@router.get("/{escalation_id}", summary="Get escalation by ID")
def get_escalation(escalation_id: int):
    for escalation in fake_escalations_db:
        if escalation["escalation_id"] == escalation_id:
            return escalation
    raise HTTPException(status_code=404, detail="Escalation not found")