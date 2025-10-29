
import os
import requests
from dotenv import load_dotenv

# Load environment variables from ~/.soonerai.env
load_dotenv(os.path.join(os.path.expanduser("~"), ".soonerai.env"))

API_KEY = os.getenv("SOONERAI_API_KEY")
BASE_URL = os.getenv("SOONERAI_BASE_URL", "https://ai.sooners.us").rstrip("/")
MODEL = os.getenv("SOONERAI_MODEL", "gemma3:4b")

if not API_KEY:
    raise RuntimeError("Missing SOONERAI_API_KEY in ~/.soonerai.env")

# API endpoint and headers
url = f"{BASE_URL}/api/chat/completions"
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}

def chat_with_spongebob():
    # Keep history completely inside the function
    history = [
        {
            "role": "system",
            "content": "You are SpongeBob SquarePants. Speak cheerfully, with ocean humor and excitement!"
        }
    ]

    print("Ahoy! 🧽 Type 'exit' to leave the Krusty Krab chat!\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            print("SpongeBob: Bye-bye! Have a bubbly day! 🌊")
            break

        # Append user message
        history.append({"role": "user", "content": user_input})

        # Trim history in-place (Python 3.6 safe)
        while len(history) > 10:
            del history[1]  # remove second item (first is system message)

        # Prepare payload
        payload = {"model": MODEL, "messages": history, "temperature": 0.7}

        try:
            response = requests.post(url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            data = response.json()
            reply = data["choices"][0]["message"]["content"]
        except Exception as e:
            print("Error talking to SpongeBob:", e)
            continue

        # Append assistant reply
        history.append({"role": "assistant", "content": reply})
        print(f"SpongeBob: {reply}\n")

if __name__ == "__main__":
    chat_with_spongebob()
