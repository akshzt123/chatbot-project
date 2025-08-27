# Hugging Face se ek chhota model use karte hain (Flan-T5 large).
# Pehli baar download hoga (3~4gb). Internet chahiye first run pe.
from transformers import pipeline

gen = pipeline("text2text-generation", model="google/flan-t5-large")

SYSTEM_PROMPT = "You are a friendly, very concise assistant. Keep answers short."
history = []  # [(role, text), ...]

def build_prompt(user_text):
    # Simple chat format
    recent = history[-4:]  # last few turns
    convo = "\n".join([f"{r}: {t}" for r, t in recent] + [f"user: {user_text}"])
    return f"{SYSTEM_PROMPT}\n{convo}"

if __name__ == "__main__":
    print("FLAN-T5 bot ready! (type 'bye' to exit)")
    while True:
        user = input("You: ").strip()
        if not user: 
            continue
        if user.lower() == "bye":
            print("Bot: Bye! 👋")
            break
        prompt = build_prompt(user)
        out = gen(prompt, max_new_tokens=128)[0]["generated_text"]
        # Model often returns everything; extract last line as bot reply
        reply = out.split("\n")[-1].strip()
        print("Bot:", reply)
        history.append(("user", user))
        history.append(("assistant", reply))
