# TF-IDF = text ko numbers mein badal ke 'similar question' dhundte hain.
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Mini knowledge base (Q/A)
PAIRS = [
    ("hello", "Hello! Kaise ho?"),
    ("what is your name", "Main MiniBot hoon."),
    ("how are you", "Main theek hoon, dhanyavaad!"),
    ("what is ai", "AI matlab computer ko smart banana."),
    ("bye", "Alvida! Phir milte hain."),
]

questions = [q for q, _ in PAIRS]
answers = [a for _, a in PAIRS]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

def get_answer(user):
    q_vec = vectorizer.transform([user])
    sims = cosine_similarity(q_vec, X)[0]
    best_i = sims.argmax()
    if sims[best_i] < 0.25:
        return "Pakka nahi. Kya aap aur seedha sawaal pooch sakte ho?"
    return answers[best_i]

if __name__ == "__main__":
    print("TF-IDF bot ready! (type 'bye' to exit)")
    while True:
        text = input("You: ").strip()
        if not text:
            continue
        if text.lower() == "bye":
            print("Bot:", get_answer(text))
            break
        print("Bot:", get_answer(text))
