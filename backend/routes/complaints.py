from fastapi import APIRouter
from models import ComplaintCreate, Complaint

router = APIRouter()

# Dummy storage - baad me database se replace karenge
fake_complaints_db = []
next_ticket_id = 1

@router.post("/complaints", response_model=Complaint)
def create_complaint(complaint: ComplaintCreate):
    global next_ticket_id

    new_complaint = {
        "ticket_id": next_ticket_id,
        "customer_name": complaint.customer_name,
        "order_id": complaint.order_id,
        "issue_description": complaint.issue_description,
        "status": "Open"
    }

    fake_complaints_db.append(new_complaint)
    next_ticket_id += 1

    return new_complaint

@router.get("/complaints/{ticket_id}", response_model=Complaint)
def get_complaint(ticket_id: int):
    for complaint in fake_complaints_db:
        if complaint["ticket_id"] == ticket_id:
            return complaint
    return {"error": "Ticket not found"}