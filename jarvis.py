
import requests
import getpass
import os

print("=" * 35)
print("       J.A.R.V.I.S AI")
print("=" * 35)

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    API_KEY = getpass.getpass("Enter your Gemini API Key: ")

URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"

history = []

print("Hello! Main Jarvis hoon.")
print("Ab main AI se powered hoon.")
print("Baat karne ke liye message likho.")
print("Band karne ke liye exit likho.")

while True:
    user = input("\nYou: ").strip()

    if user.lower() in ["exit", "quit", "bye"]:
        print("Jarvis: Goodbye! Phir milenge.")
        break

    if not user:
        continue

    history.append({
        "role": "user",
        "parts": [{"text": user}]
    })

    data = {
        "systemInstruction": {
            "parts": [{
                "text": "Tum Jarvis ho, ek intelligent personal assistant. User se Hinglish mein friendly aur simple language mein baat karo. Hamesha helpful jawab do."
            }]
        },
        "contents": history
    }

    try:
        response = requests.post(
            URL,
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": API_KEY
            },
            json=data,
            timeout=60
        )

        result = response.json()

        if response.status_code == 200:
            answer = result["candidates"][0]["content"]["parts"][0]["text"]
            print("\nJarvis:", answer)

            history.append({
                "role": "model",
                "parts": [{"text": answer}]
            })

            history = history[-12:]
        else:
            print("Jarvis Error:", result.get("error", {}).get("message", result))

    except Exception as e:
        print("Connection Error:", e)

