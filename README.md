# AI Chatbot Project

This repository demonstrates how to build chatbots step by step, starting from a simple rule-based approach and progressing towards advanced implementations using NLP, Hugging Face models, local LLMs (Ollama), and OpenAI APIs.  
The project also includes a **Streamlit web interface** to interact with the chatbot in your browser.

---

## 📂 Project Structure

2_rule_based/ → Rule-based chatbot (if/else logic)
3_nlp_tfidf/ → TF-IDF similarity-based chatbot
4_huggingface_transformers/ → Transformer-based chatbot (Flan-T5 via Hugging Face)
5_local_llm_ollama/ → Local LLM chatbot with Ollama (Llama 3, Mistral, etc.)
6_openai_api/ → OpenAI GPT-4o-mini chatbot
7_streamlit_ui/ → Web interface built with Streamlit
.env.example → Example environment variables
requirements.txt → Python dependencies


---

## ⚙️ Setup

1. **Clone the repository**
```bash
git clone https://github.com/akshzt123/chatbot.git
cd chatbot


Create and activate a virtual environment

python -m venv .venv
# Activate
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate


Install dependencies

pip install -r requirements.txt


Set up environment variables

cp .env.example .env


Add your OpenAI API key if you want to use the OpenAI chatbot.

Example:

OPENAI_API_KEY=your_api_key_here

🚀 Running the Chatbots
Rule-based chatbot
python 2_rule_based/chatbot.py

TF-IDF chatbot
python 3_nlp_tfidf/chatbot.py

Hugging Face Transformer chatbot
python 4_huggingface_transformers/chatbot.py

Local LLM with Ollama

Make sure Ollama
 is installed and running.

ollama run llama3
python 5_local_llm_ollama/chatbot.py

OpenAI API chatbot
python 6_openai_api/chatbot.py

💻 Streamlit Web Interface

Run the following command to launch the Streamlit app:

streamlit run 7_streamlit_ui/app.py


This will open a web interface in your browser where you can interact with the chatbot and choose different models.