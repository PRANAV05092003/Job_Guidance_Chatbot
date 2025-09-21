from typing import Tuple

QUOTES = [
    ("Success is the sum of small efforts, repeated day in and day out.", "Robert Collier"),
    ("The future depends on what you do today.", "Mahatma Gandhi"),
    ("It always seems impossible until it’s done.", "Nelson Mandela"),
]

# Stub implementation; replace with your ML logic or curated list

def get_quote(tone: str | None = None) -> Tuple[str, str | None]:
    if tone and tone.lower().startswith("upli"):
        return QUOTES[0]
    return QUOTES[1]
