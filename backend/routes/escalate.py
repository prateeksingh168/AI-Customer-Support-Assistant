from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

# Dummy storage - baad me database se replace karenge
fake_escalations_db = []
next_escalation_id = 1

class EscalationRequest(BaseModel):
    customer_name: str
    query: str
    reason: str  # e.g. "AI could not resolve", "Customer requested human"

@router.post("/escalate")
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