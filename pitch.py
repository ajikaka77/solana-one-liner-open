PITCH = "I switched to Solana because I got tired of my own payments taking longer than my builds — under a cent a move, and my rent clears before my test suite does."


def validate(text):
    return "\n" not in text and "\r" not in text and len(text) <= 200
