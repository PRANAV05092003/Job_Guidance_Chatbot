# Stub chat; replace with your LLM or Gemini integration

def chat_reply(message: str, context: str | None = None) -> str:
    base = "I am your AI career mentor. "
    if context:
        base += f"Considering your context ({context}): "
    return base + f"You said: '{message}'. Here's guidance: break goals into small steps and stay consistent."
