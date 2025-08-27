import os, requests
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
from transformers import pipeline

load_dotenv()

st.set_page_config(page_title="Chatbot – Step by Step", page_icon="🤖")
st.title("🤖 Chatbot – Step by Step Demo")

engine = st.sidebar.selectbox(
    "Choose Engine",
    ["Rule-based", "TF-IDF", "HuggingFace (Flan-T5)", "Ollama (local)", "OpenAI API"]
)

st.sidebar.caption("Tip: Fill .env for OpenAI; run `ollama run llama3` for Ollama.")

if "history" not in st.session_state:
    st.session_state.history = []  # list of (role, text)

SYSTEM = st.sidebar.text_area("System Prompt", "You are a helpful, concise assistant.", height=120)
user_text = st.chat_input("Type your message...")

def show_history():
    for role, text in st.session_state.history:
        with st.chat_message("user" if role=="user" else "assistant"):
            st.markdown(text)

def add_turn(role, text):
    st.session_state.history.append((role, text))

def rule_based_reply(text):
    import re
    RULES = [
        (r"\bhello|hi|hey\b", "Hello! 😊 Main ek simple rule-based bot hoon."),
        (r"\bhow are you\b", "Main mast hoon! Tum kaise ho?"),
        (r"\bname\b", "Mera naam MiniBot hai."),
        (r"\bbye\b", "Bye! Phir milte hain 👋"),
    ]
    t = text.lower()
    for p, a in RULES:
        if re.search(p, t): return a
    return "Mujhe samajh nahi aaya. Thoda aur simple bolo? 🙂"

@st.cache_resource
def get_tfidf():
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    PAIRS = [
        ("hello", "Hello! Kaise ho?"),
        ("what is your name", "Main MiniBot hoon."),
        ("how are you", "Main theek hoon, dhanyavaad!"),
        ("what is ai", "AI matlab computer ko smart banana."),
        ("bye", "Alvida! Phir milte hain."),
    ]
    qs = [q for q,_ in PAIRS]; ans = [a for _,a in PAIRS]
    vec = TfidfVectorizer().fit(qs)
    X = vec.transform(qs)
    return vec, X, ans

@st.cache_resource
def get_flan():
    return pipeline("text2text-generation", model="google/flan-t5-small")

def tfidf_reply(text):
    from sklearn.metrics.pairwise import cosine_similarity
    vec, X, ans = get_tfidf()
    qv = vec.transform([text])
    sims = cosine_similarity(qv, X)[0]
    i = sims.argmax()
    return ans[i] if sims[i] >= 0.25 else "Pakka nahi. Thoda aur simple poochho?"

def flan_reply(text):
    gen = get_flan()
    hist = "\n".join([f"{r}: {t}" for r,t in st.session_state.history[-6:]] + [f"user: {text}"])
    prompt = f"{SYSTEM}\n{hist}\nassistant:"
    out = gen(prompt, max_new_tokens=128)[0]["generated_text"]
    return out.split("\n")[-1].strip()

def ollama_reply(text):
    url = "http://localhost:11434/api/generate"
    hist = "\n".join([f"{r}: {t}" for r,t in st.session_state.history[-6:]] + [f"user: {text}"])
    prompt = f"{SYSTEM}\n{hist}\nassistant:"
    r = requests.post(url, json={"model":"llama3","prompt":prompt,"stream":False})
    r.raise_for_status()
    return r.json().get("response","").strip()

def openai_reply(text):
    client = OpenAI()
    msgs = [{"role":"system","content":SYSTEM}] + [
        {"role": r, "content": t} for r,t in st.session_state.history
    ] + [{"role":"user","content":text}]
    out = client.chat.completions.create(model="gpt-4o-mini", messages=msgs)
    return out.choices[0].message.content

show_history()

if user_text:
    add_turn("user", user_text)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            if engine=="Rule-based":
                reply = rule_based_reply(user_text)
            elif engine=="TF-IDF":
                reply = tfidf_reply(user_text)
            elif engine=="HuggingFace (Flan-T5)":
                reply = flan_reply(user_text)
            elif engine=="Ollama (local)":
                reply = ollama_reply(user_text)
            else:
                reply = openai_reply(user_text)
            st.markdown(reply)
    add_turn("assistant", reply)

st.sidebar.button("Clear Chat", on_click=lambda: st.session_state.setdefault("history", []).clear())
