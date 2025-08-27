# Rule-based chatbot = agar user X bole to Y bolo.
import re

RULES = [
    (r"\bhello|hi|hey\b", "Hello! 😊 Main ek simple rule-based bot hoon."),
    (r"\bhow are you\b", "Main mast hoon! Tum kaise ho?"),
    (r"\bname\b", "Mera naam MiniBot hai."),
    (r"\bbye\b", "Bye! Phir milte hain 👋"),
]

def respond(user):
    user_l = user.lower()
    for pattern, answer in RULES:
        if re.search(pattern, user_l):
            return answer
    return "Mujhe samajh nahi aaya. Thoda aur simple bolo? 🙂"

if __name__ == "__main__":
    print("Rule-based chatbot ready! (type 'bye' to exit)")
    while True:
        text = input("You: ")
        if not text.strip(): 
            continue
        if "bye" in text.lower():
            print("Bot:", respond(text))
            break
        print("Bot:", respond(text))
