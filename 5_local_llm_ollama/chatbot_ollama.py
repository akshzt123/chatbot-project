# Ollama ko local run karna hota hai: `ollama run llama3` (ya mistral)
# Yeh script HTTP API use karta hai (http://localhost:11434)
import requests, json

MODEL = "llama3"  # change to "mistral" if you like
URL = "http://localhost:11434/api/generate"
SYSTEM = "You are a helpful, very concise assistant."

history = []

def build_prompt(user):
    turns = "\n".join([f"{r}: {t}" for r, t in history[-6:]] + [f"user: {user}"])
    return f"{SYSTEM}\n{turns}\nassistant:"

def ask_ollama(prompt):
    r = requests.post(URL, json={"model": MODEL, "prompt": prompt, "stream": False})
    r.raise_for_status()
    data = r.json()
    return data.get("response", "").strip()

if __name__ == "__main__":
    print("Ollama bot ready! (type 'bye' to exit)")
    while True:
        user = input("You: ").strip()
        if not user: 
            continue
        if user.lower() == "bye":
            print("Bot: Bye! 👋")
            break
        prompt = build_prompt(user)
        reply = ask_ollama(prompt)
        print("Bot:", reply)
        history.append(("user", user))
        history.append(("assistant", reply))
