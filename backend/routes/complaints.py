from fastapi import APIRouter, HTTPException
from models import ComplaintCreate, Complaint, StatusUpdate

router = APIRouter(prefix="/complaints", tags=["Complaints"])

fake_complaints_db = []
next_ticket_id = 1

@router.post("/", response_model=Complaint, summary="Create a new complaint")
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

@router.get("/", response_model=list[Complaint], summary="Get all complaints")
def get_all_complaints():
    return fake_complaints_db

@router.get("/{ticket_id}", response_model=Complaint, summary="Get complaint by ticket ID")
def get_complaint(ticket_id: int):
    for complaint in fake_complaints_db:
        if complaint["ticket_id"] == ticket_id:
            return complaint
    raise HTTPException(status_code=404, detail="Ticket not found")

@router.patch("/{ticket_id}/status", response_model=Complaint, summary="Update complaint status")
def update_complaint_status(ticket_id: int, status_update: StatusUpdate):
    for complaint in fake_complaints_db:
        if complaint["ticket_id"] == ticket_id:
            complaint["status"] = status_update.status
            return complaint
    raise HTTPException(status_code=404, detail="Ticket not found")