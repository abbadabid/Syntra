# Syntra Chatbot

A conversational AI chatbot built with **LangGraph** and **Streamlit**, powered by Google Gemini.

## Features

- Multi-turn conversations with persistent memory across messages
- Clean chat UI via Streamlit
- LangGraph state machine backend for structured conversation flow
- Powered by Google Gemini (`gemini-3.5-flash-lite`)

## Project Structure

```
├── langgraph_backend.py   # LangGraph graph definition and chatbot logic
├── streamlit_frontend.py  # Streamlit UI
└── code.ipynb             # Exploration notebook
```

## Setup

**1. Clone the repo**
```bash
git clone git@github.com-personal:abbadabid/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # on Windows: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install streamlit langgraph langchain-core langchain-google-genai python-dotenv
```

**4. Set up your API key**

Create a `.env` file in the project root:
```
GOOGLE_API_KEY=your_google_api_key_here
```

## Run

```bash
streamlit run streamlit_frontend.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| LLM | Google Gemini via `langchain-google-genai` |
| Orchestration | LangGraph |
| Memory | LangGraph `MemorySaver` |
| UI | Streamlit |
