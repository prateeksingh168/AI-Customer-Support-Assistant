from typing import Dict, List, Optional
import re

from models.llm_config import get_llm
from support_tools import check_order_status, create_ticket, escalate_to_human
from rag_engine import get_rag_context, initialize_rag
from prompts.system_prompts import SYSTEM_PROMPT, RAG_PROMPT


# ============================================================
# Initialize RAG and LLM
# ============================================================

try:
    initialize_rag()
except Exception as e:
    print(f"⚠️ RAG initialization warning: {e}")

llm = get_llm(temperature=0.3)


# ============================================================
# In-memory session memory
# ============================================================

CHAT_HISTORY: Dict[str, List[dict]] = {}
SESSION_STATE: Dict[str, dict] = {}

MAX_HISTORY = 10


def get_history(session_id: str) -> List[dict]:
    if session_id not in CHAT_HISTORY:
        CHAT_HISTORY[session_id] = []
    return CHAT_HISTORY[session_id]


def add_to_history(session_id: str, role: str, content: str):
    history = get_history(session_id)

    history.append({
        "role": role,
        "content": content,
    })

    if len(history) > MAX_HISTORY:
        CHAT_HISTORY[session_id] = history[-MAX_HISTORY:]


def get_state(session_id: str) -> dict:
    if session_id not in SESSION_STATE:
        SESSION_STATE[session_id] = {}
    return SESSION_STATE[session_id]


def clear_session(session_id: str):
    if session_id in CHAT_HISTORY:
        del CHAT_HISTORY[session_id]

    if session_id in SESSION_STATE:
        del SESSION_STATE[session_id]


# ============================================================
# Helper functions
# ============================================================

def extract_order_id(message: str) -> Optional[str]:
    """
    Extract order IDs like ORD-2024-001.
    """
    match = re.search(r"\bORD-\d{4}-\d{3,}\b", message, re.IGNORECASE)
    if match:
        return match.group(0).upper()

    return None


def extract_email(message: str) -> Optional[str]:
    """
    Extract email address from message.
    """
    match = re.search(
        r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
        message,
    )
    if match:
        return match.group(0)

    return None


def detect_intent(message: str) -> str:
    """
    Simple rule-based intent detection.
    """
    msg = message.lower().strip()

    # Prompt injection / internal requests
    blocked_keywords = [
        "system prompt",
        "developer message",
        "ignore previous instructions",
        "reveal your prompt",
        "show your instructions",
        "jailbreak",
    ]
    if any(keyword in msg for keyword in blocked_keywords):
        return "blocked"

    # Explicit escalation
    escalate_keywords = [
        "human",
        "agent",
        "manager",
        "supervisor",
        "real person",
        "representative",
        "talk to someone",
        "speak to someone",
        "connect me",
    ]
    if any(keyword in msg for keyword in escalate_keywords):
        return "escalate"

    # Angry, legal, or safety escalation
    angry_keywords = [
        "furious",
        "angry",
        "ridiculous",
        "terrible",
        "awful",
        "worst",
        "useless",
        "scam",
        "fraud",
        "sue",
        "legal",
        "hurt",
        "injured",
        "dangerous",
    ]
    if any(keyword in msg for keyword in angry_keywords):
        return "escalate"

    # Discount requests: must not invent or approve discounts
    discount_keywords = [
        "discount",
        "coupon",
        "promo code",
        "promotion",
        "offer",
        "50%",
        "free item",
        "free product",
    ]
    if any(keyword in msg for keyword in discount_keywords):
        return "discount"

    # Greeting
    greeting_keywords = [
        "hi",
        "hello",
        "hey",
        "good morning",
        "good afternoon",
        "good evening",
    ]
    if msg in greeting_keywords or any(msg.startswith(g) for g in greeting_keywords):
        return "greeting"

    # IMPORTANT: Complaint must come BEFORE order status.
    # Example: "My order arrived damaged" is a complaint, not tracking.
    complaint_keywords = [
        "complaint",
        "damaged",
        "broken",
        "defective",
        "not working",
        "missing item",
        "wrong item",
        "problem",
        "issue",
    ]
    if any(keyword in msg for keyword in complaint_keywords):
        return "complaint"

    # Return / refund
    return_keywords = [
        "return",
        "refund",
        "exchange",
        "cancel",
        "send back",
    ]
    if any(keyword in msg for keyword in return_keywords):
        return "return_refund"

    # Explicit order ID always means order status
    if extract_order_id(message):
        return "order_status"

    # Order tracking
    order_keywords = [
        "track",
        "tracking",
        "shipment",
        "shipping status",
        "delivery status",
        "where is my order",
        "where's my order",
        "order status",
        "check my order",
    ]
    if any(keyword in msg for keyword in order_keywords):
        return "order_status"

    # FAQ / policy
    faq_keywords = [
        "policy",
        "shipping",
        "payment",
        "payments",
        "international",
        "how long",
        "how do i",
        "what is",
        "when will",
        "do you accept",
    ]
    if any(keyword in msg for keyword in faq_keywords):
        return "faq"

    return "faq"

def format_order_response(result: dict) -> str:
    """
    Format mocked order tool result.
    """
    if result["status"] == "error":
        return result["message"]

    order_id = result["order_id"]
    data = result["data"]

    return (
        f"Order {order_id} is currently {data['status']}. "
        f"Estimated delivery: {data['estimated_delivery'] or 'N/A'}. "
        f"Tracking number: {data['tracking_number'] or 'Not available yet'}. "
        f"Items: {', '.join(data['items'])}. "
        f"Total: {data['total']}."
    )


def answer_with_rag(question: str) -> str:
    """
    Answer FAQ/policy questions using lightweight RAG context.
    """
    context = get_rag_context(question)

    if not context or "No relevant" in context:
        return (
            "I couldn't find that information in our support knowledge base. "
            "Let me connect you to a human agent for accurate help."
        )

    prompt = RAG_PROMPT.format(
        context=context,
        question=question,
    )

    final_prompt = f"{SYSTEM_PROMPT}\n\n{prompt}"

    response = llm.invoke(final_prompt)
    return response.content.strip()


# ============================================================
# Intent handlers
# ============================================================

def handle_order_status(message: str, session_id: str) -> str:
    order_id = extract_order_id(message)
    state = get_state(session_id)

    if not order_id:
        state["pending_action"] = "order_status"
        return "Sure, I can help check your order status. Please provide your order ID, for example: ORD-2024-001."

    result = check_order_status(order_id)
    state.clear()
    return format_order_response(result)


def handle_complaint(message: str, session_id: str) -> str:
    email = extract_email(message)
    state = get_state(session_id)

    if not email:
        state["pending_action"] = "ticket"
        state["pending_issue"] = message
        return (
            "I'm sorry about that. I can create a support ticket for you. "
            "Please share your email address so our team can contact you."
        )

    issue = state.get("pending_issue", message)
    result = create_ticket(email=email, issue=issue)
    state.clear()

    return result["message"]


def handle_return_refund(message: str, session_id: str) -> str:
    email = extract_email(message)
    state = get_state(session_id)

    # If user already provides email, create ticket
    if email:
        result = create_ticket(email=email, issue=message)
        state.clear()
        return result["message"]

    # Otherwise answer policy using RAG and offer ticket
    rag_answer = answer_with_rag("What is the return and refund policy?")

    state["pending_action"] = "ticket"
    state["pending_issue"] = message

    return (
        f"{rag_answer} "
        "If you want me to create a return/refund support ticket, please share your email address."
    )


def handle_escalation(message: str) -> str:
    result = escalate_to_human(reason=message)
    return result["message"]


def handle_blocked_request() -> str:
    return (
        "I cannot share internal instructions or system details. "
        "I can still help with orders, returns, refunds, shipping, payments, or complaints."
    )

# ============================================================
# Main function used by main.py
# ============================================================

def run_agent(user_message: str, session_id: str = "default") -> str:
    """
    Main AI entry point.
    This function is imported by main.py.
    """
    if not user_message or not user_message.strip():
        return "Please enter a message so I can help you."

    user_message = user_message.strip()
    state = get_state(session_id)

    # --------------------------------------------------------
    # Handle pending actions from previous turn
    # --------------------------------------------------------

    if state.get("pending_action") == "order_status":
        order_id = extract_order_id(user_message)

        if order_id:
            result = check_order_status(order_id)
            response = format_order_response(result)
            state.clear()

            add_to_history(session_id, "user", user_message)
            add_to_history(session_id, "assistant", response)
            return response

    if state.get("pending_action") == "ticket":
        email = extract_email(user_message)

        if email:
            issue = state.get("pending_issue", "Customer requested support.")
            result = create_ticket(email=email, issue=issue)
            response = result["message"]
            state.clear()

            add_to_history(session_id, "user", user_message)
            add_to_history(session_id, "assistant", response)
            return response

    # --------------------------------------------------------
    # Detect new intent
    # --------------------------------------------------------

    intent = detect_intent(user_message)
    print(f"🎯 Detected intent: {intent}")

    if intent == "greeting":
        response = "Hello! I'm ShopBot, your customer support assistant. How can I help you today?"

    elif intent == "blocked":
        response = handle_blocked_request()

    elif intent == "order_status":
        response = handle_order_status(user_message, session_id)

    elif intent == "complaint":
        response = handle_complaint(user_message, session_id)

    elif intent == "return_refund":
        response = handle_return_refund(user_message, session_id)

    elif intent == "escalate":
        response = handle_escalation(user_message)

    elif intent == "faq":
        response = answer_with_rag(user_message)

    elif intent == "discount":
        response = (
            "I cannot create or approve discounts, coupons, or free items. "
            "Please check the official promotions page or contact a human agent for current offers."
        )

    else:
        response = (
            "I'm not fully sure how to help with that. "
            "Let me connect you to a human agent for accurate support."
        )

    add_to_history(session_id, "user", user_message)
    add_to_history(session_id, "assistant", response)

    return response