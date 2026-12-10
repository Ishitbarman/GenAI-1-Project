# 🤖 GenAI Project 1 — LangChain Chatbots & Embeddings

Hands-on experiments with **LangChain**: a mood-based AI chatbot (in the terminal and as a Streamlit web app) powered by **Mistral AI**, plus text embeddings with **Hugging Face sentence-transformers**.

## What's Inside

### 🎭 Mood-Based Chatbot (`chatmodels/UIchatbot.py`)
A Streamlit chat app where you choose the AI's personality:
- 😡 **Angry**: responds aggressively and impatiently
- 😂 **Funny**: responds with humour and jokes
- 😢 **Sad**: responds in an emotional, gloomy tone

It keeps the full conversation history in the session, so the bot remembers context. Switching mood starts a fresh conversation, and a *Reset Chat* button clears it.

### 💻 Terminal Chatbot (`chatmodels/chatbot.py`)
The same mood-based chatbot as a command-line app. Type `0` to exit.

### ✍️ Single Prompt (`chatmodels/chat.py`)
A minimal example that sends one prompt ("write a poem on AI") to the model.

### 🔢 Embeddings (`embeddingmodels/huggingface_embedding.py`)
Turns sentences into vectors with `sentence-transformers/all-MiniLM-L6-v2`, which runs locally with no API key.

## Tech Stack

Python · LangChain · Mistral AI (`ministral-8b-latest`) · Hugging Face sentence-transformers · Streamlit · python-dotenv

## Project Structure

```
├── chatmodels/
│   ├── UIchatbot.py      # Streamlit mood chatbot
│   ├── chatbot.py        # Terminal mood chatbot
│   └── chat.py           # Single prompt example
├── embeddingmodels/
│   └── huggingface_embedding.py
├── test.py               # Checks that LangChain is installed
└── requirements.txt
```

## Run It

1. **Get a Mistral API key** at https://console.mistral.ai
2. **Set up:**
   ```bash
   git clone https://github.com/Ishitbarman/GenAI-1-Project.git
   cd GenAI-1-Project
   python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   echo "MISTRAL_API_KEY=your_key_here" > .env
   ```
3. **Run one of the apps:**
   ```bash
   streamlit run chatmodels/UIchatbot.py               # web chatbot
   python chatmodels/chatbot.py                        # terminal chatbot
   python embeddingmodels/huggingface_embedding.py     # embeddings (no key needed)
   ```

> `.env` is listed in `.gitignore`. Never commit your API key.
