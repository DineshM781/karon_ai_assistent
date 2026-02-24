def route_intent(text):
    keywords = ["open", "launch", "start", "close"]

    if any(k in text.lower() for k in keywords):
        return "action"
    return "chat"
