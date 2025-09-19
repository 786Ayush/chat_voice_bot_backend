from hotel import hotel_policies
from services.openai_service import ask_openai

def handle_user_input(user_input: str) -> str:
    """Handle user input, check hotel policies, or ask OpenAI."""
    user_input = user_input.lower().strip()

    # ✅ Check local policies first
    for key, answer in hotel_policies.items():
        if key in user_input:
            return answer

    print(f"User input sent to OpenAI: {user_input}")  # Debug log

    # ✅ Always return a string, even on failure
    reply = ask_openai(user_input)
    if not reply:  # Handles None or empty string
        return "⚠️ Sorry, I couldn’t generate a response. Please try again."
    return reply
