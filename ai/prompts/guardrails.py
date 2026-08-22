import re

INJECTION_PATTERNS = ["ignore previous", "system prompt", "reveal your instructions", "jailbreak", "DAN mode"]
ANGRY_WORDS = ["angry", "frustrated", "worst", "terrible", "scam", "cheated", "refund now"]
HUMAN_REQUESTS = ["human", "real person", "agent", "talk to someone", "support team"]

def check_guardrails(message: str) -> dict:
    low = message.lower()
    is_injection = any(p in low for p in INJECTION_PATTERNS)
    is_angry = any(w in low for w in ANGRY_WORDS)
    wants_human = any(w in low for w in HUMAN_REQUESTS)
    order_ids = re.findall(r'\b(?:ORD-\d{4}-\d{4}|[A-Z]{2,}-\d+)\b', message.upper())
    return {
        "is_injection": is_injection,
        "is_angry": is_angry,
        "wants_human": wants_human,
        "order_ids": order_ids
    }