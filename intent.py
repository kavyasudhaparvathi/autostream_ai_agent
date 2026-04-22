def detect_intent(user_input):
    text = user_input.lower()

    if any(word in text for word in ["hi", "hello", "hey"]):
        return "greeting"

    elif any(word in text for word in ["price", "pricing", "cost", "plan"]):
        return "query"

    elif any(word in text for word in ["buy", "subscribe", "try", "start", "pro plan"]):
        return "high_intent"

    else:
        return "unknown"
