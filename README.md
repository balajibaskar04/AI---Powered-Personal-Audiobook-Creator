# AI-Powered Personal Audiobook Creator

## Overview
This project allows users to upload a PDF, extract and summarize chapters using LLMs, convert summaries to audio, and deploy the result as a podcast episode.

## Project Structure
```
AI---Powered-Personal-Audiobook-Creator/
├── frontend/
│   └── streamlit_app.py
├── backend/
│   └── app.py
├── requirements.txt
└── README.md
```

## Tech Stack
- Python
- Streamlit (Frontend)
- FastAPI (Backend)
- LangChain, PyPDFLoader
- Regex, LLM API, TTS, Podcast Hosting API

## Setup
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Run backend:
   ```
   uvicorn backend.app:app --reload
   ```
3. Run frontend:
   ```
   streamlit run frontend/streamlit_app.py
   ```

## Workflow
1. Voice Setup
2. Content Processing (PDF upload, chapter extraction, summarization)
3. Audio Generation
4. Deployment to Podcast App

---
This is a base implementation. Extend each phase for full functionality.
