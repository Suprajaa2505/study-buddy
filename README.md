# Study Buddy

An AI-powered study assistant that lets you upload a PDF and ask questions about it,
with conversational memory across the chat session.

## Features
- Upload any PDF document
- Text extraction and chunking
- Keyword-based retrieval to find relevant content
- Multi-turn conversation memory (remembers last 5 messages)
- Distinguishes follow-up questions from new unrelated topics
- Honest fallback when an answer isn't in the document
- Markdown rendering for code examples in answers

## Tech Stack
- Python, Flask, Flask Blueprints
- Google Gemini API
- SQLite
- PyPDF2
- React, react-markdown

## How It Works
1. User uploads a PDF — text is extracted and split into 500-word chunks
2. Chunks are stored in SQLite, tied to a unique session id
3. When a question is asked, the most relevant chunks are retrieved using keyword matching
4. Last 5 messages of conversation history are included for context
5. Gemini answers using the retrieved chunk + history, with clear instructions
   to stay grounded in the document and avoid hallucination

## Setup

### Backend
cd backend
pip install -r requirements.txt
Create a .env file with GEMINI_API_KEY=your_key_here
python app.py

### Frontend
cd frontend
npm install
npm start

## Usage
1. Start Flask backend on port 5000
2. Start React frontend on port 3000
3. Upload a PDF
4. Ask questions about its content in the chat interface