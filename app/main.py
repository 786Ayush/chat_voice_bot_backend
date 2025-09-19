# hotel_bot.py
import os
from dotenv import load_dotenv
from openai import OpenAI
from hotel import hotel_policies

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("❌ Error: OPENAI_API_KEY not found.")
    exit()

client = OpenAI(api_key=api_key)

def ask_openai(prompt):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful hotel receptionist."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"⚠️ Could not connect to OpenAI: {e}"

def hotel_bot():
    print("🤖: Welcome to Sunrise Hotel! Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ").strip().lower()

        if user_input == "exit":
            print("🤖: Thanks for chatting with Sunrise Hotel. Have a great day!")
            break

        # Check if user_input matches any known policy keyword
        matched = None
        for key, answer in hotel_policies.items():
            if key in user_input:
                matched = answer
                break

        if matched:
            print(f"🤖: {matched}")
        else:
            reply = ask_openai(user_input)
            print(f"🤖: {reply}")

if __name__ == "__main__":
    hotel_bot()
