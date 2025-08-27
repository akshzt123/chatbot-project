# OpenAI use karne ke liye: pip install openai && .env me OPENAI_API_KEY set karo.
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()
MODEL = "gpt-4o-mini"  # cost-effective + strong

SYSTEM = "You are a helpful, kid-friendly assistant. Answer simply and briefly."
history = []  # list of {"role": "user"/"assistant", "content": "..."}

def chat_once(user_text):
    messages = [{"role": "system", "content": SYSTEM}] + history + [{"role": "user", "content": user_text}]
    resp = client.chat.completions.create(model=MODEL, messages=messages)
    return resp.choices[0].message.content

if __name__ == "__main__":
    print("OpenAI bot ready! (type 'bye' to exit)")
    while True:
        user = input("You: ").strip()
        if not user: 
            continue
        if user.lower() == "bye":
            print("Bot: Bye! 👋")
            break
        reply = chat_once(user)
        print("Bot:", reply)
        history.append({"role": "user", "content": user})
        history.append({"role": "assistant", "content": reply})
