from typing import Dict, Any
import uuid
from datetime import datetime, timedelta
from langchain_core.tools import tool


# ============================================================
# Mock Order Data
# ============================================================
MOCK_ORDERS = {
    "ORD-2024-001": {
        "status": "Shipped",
        "estimated_delivery": (datetime.now() + timedelta(days=2)).strftime("%Y-%m-%d"),
        "tracking_number": "SHIP123456789",
        "items": ["Wireless Headphones", "Phone Case"],
        "total": "$129.99",
    },
    "ORD-2024-002": {
        "status": "Processing",
        "estimated_delivery": (datetime.now() + timedelta(days=5)).strftime("%Y-%m-%d"),
        "tracking_number": None,
        "items": ["Laptop Stand"],
        "total": "$49.99",
    },
    "ORD-2024-003": {
        "status": "Delivered",
        "estimated_delivery": (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d"),
        "tracking_number": "SHIP987654321",
        "items": ["Smart Watch"],
        "total": "$199.99",
    },
    "ORD-2024-004": {
        "status": "Cancelled",
        "estimated_delivery": None,
        "tracking_number": None,
        "items": ["Bluetooth Speaker"],
        "total": "$89.99",
    },
}

MOCK_TICKETS = []


# ============================================================
# Normal Python Tool Functions
# ============================================================
def check_order_status(order_id: str) -> Dict[str, Any]:
    order_id = order_id.upper().strip()

    if order_id in MOCK_ORDERS:
        return {
            "status": "success",
            "order_id": order_id,
            "data": MOCK_ORDERS[order_id],
        }

    return {
        "status": "error",
        "order_id": order_id,
        "message": f"Order {order_id} not found. Please check the order ID.",
    }


def create_ticket(email: str, issue: str) -> Dict[str, Any]:
    ticket_id = f"TKT-{uuid.uuid4().hex[:8].upper()}"

    MOCK_TICKETS.append({
        "ticket_id": ticket_id,
        "email": email,
        "issue": issue,
        "status": "Open",
        "created_at": datetime.now().isoformat(),
    })

    return {
        "status": "success",
        "ticket_id": ticket_id,
        "message": f"Ticket {ticket_id} created successfully. Our team will contact you within 24 hours.",
    }


def escalate_to_human(reason: str) -> Dict[str, Any]:
    return {
        "status": "success",
        "reason": reason,
        "message": "Connecting you to a human agent. Estimated wait time: 2-5 minutes.",
        "escalation_id": f"ESC-{uuid.uuid4().hex[:6].upper()}",
    }


# ============================================================
# LangChain Tool Wrappers
# ============================================================
@tool
def check_order_status_tool(order_id: str) -> str:
    """
    Check the status of a customer's order.
    Requires order_id like ORD-2024-001.
    """
    result = check_order_status(order_id)

    if result["status"] == "success":
        data = result["data"]

        return (
            f"Order {order_id} is currently {data['status']}.\n"
            f"Estimated delivery: {data['estimated_delivery'] or 'N/A'}\n"
            f"Tracking number: {data['tracking_number'] or 'Not available yet'}\n"
            f"Items: {', '.join(data['items'])}\n"
            f"Total: {data['total']}"
        )

    return result["message"]


@tool
def create_ticket_tool(email: str, issue: str) -> str:
    """
    Create a support ticket for complaints, returns, damaged products, or complex issues.
    Requires customer email and issue description.
    """
    result = create_ticket(email, issue)
    return result["message"]


@tool
def escalate_to_human_tool(reason: str) -> str:
    """
    Escalate the conversation to a human support agent.
    Requires a reason for escalation.
    """
    result = escalate_to_human(reason)
    return result["message"]


TOOLS = [
    check_order_status_tool,
    create_ticket_tool,
    escalate_to_human_tool,
]