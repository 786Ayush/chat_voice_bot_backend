import os
from dotenv import load_dotenv
from openai import OpenAI
from hotel import hotel_policies  # ✅ Import your policies

# Load API key
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("❌ Error: OPENAI_API_KEY not found.")

client = OpenAI(api_key=api_key)

def ask_openai(prompt: str) -> str:
    """
    Send a prompt to OpenAI and return the response.
    Includes hotel policies so the model answers consistently.
    """
    try:
        # 🟢 Build a context string from the hotel_policies dictionary
        policies_text = "\n\n".join(
            f"{key.replace('_', ' ').title()}: {value}"
            for key, value in hotel_policies.items()
        )

        # 🟢 Combine policies with the user prompt
        messages = [
            {
                "role": "system",
                "content": (
                    "You are a helpful hotel receptionist of Taj Hotel. "
                    "Answer ONLY using the policies provided below. "
                    "If the answer is not in the policies, politely say you are unsure.\n\n"
                    f"Hotel Policies:\n{policies_text}"
                ),
            },
            {"role": "user", "content": prompt},
        ]

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            max_tokens=200,  # Allow enough space for answers
            temperature=0,   # Low randomness for consistent answers
        )

        assistant_reply = response.choices[0].message.content
        return assistant_reply.strip() if assistant_reply else None

    except Exception as e:
        print(f"OpenAI error: {e}")
        return None

# ✅ Example usage
if __name__ == "__main__":
    user_question = "What time is check-in and check-out?"
    answer = ask_openai(user_question)
    print("Assistant:", answer)
