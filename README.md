# AI Study Buddy

An AI-powered study assistant that allows users to upload PDF documents and ask questions about their content. The application retrieves relevant document sections using keyword-based retrieval and generates contextual responses with Google Gemini while maintaining short-term conversation memory.

---

## Features

- Upload PDF documents
- Automatic text extraction and chunking
- Keyword-based retrieval for relevant document sections
- Multi-turn conversation memory
- Follow-up question handling
- Grounded responses using retrieved document content
- Markdown rendering for code snippets

---

## Tech Stack

### Backend

- Python
- Flask
- Flask Blueprints
- SQLite
- PyPDF2

### Frontend

- React.js
- react-markdown

### AI

- Google Gemini API

---

## How It Works

1. Users upload a PDF document.
2. Text is extracted using PyPDF2.
3. The document is split into approximately 500-word chunks.
4. Processed chunks are stored in SQLite with a unique session ID.
5. When a question is asked, the application retrieves the most relevant chunks using keyword matching.
6. The previous five chat messages are included for conversational context.
7. Gemini generates an answer using the retrieved content while remaining grounded in the uploaded document.

---

## Architecture

```
PDF Upload
     │
     ▼
PyPDF2
     │
     ▼
Text Chunking
     │
     ▼
SQLite Storage
     │
     ▼
Keyword Retrieval
     │
     ▼
Gemini API
     │
     ▼
React Chat Interface
```

---

## Technical Highlights

- Modular backend using Flask Blueprints
- PDF processing and document chunking
- Keyword-based retrieval pipeline
- Session-based conversation memory
- Prompt grounding to reduce hallucinations
- REST API communication between React and Flask

---

## Project Structure

```
backend/
frontend/
README.md
```

---

## Setup

### Backend

```bash
cd backend
pip install -r requirements.txt
```

Create a `.env` file

```
GEMINI_API_KEY=your_api_key
```

Run the backend

```bash
python app.py
```

### Frontend

```bash
cd frontend
npm install
npm start
```

---

## Future Improvements

- Embedding-based semantic retrieval
- Multiple document support
- User authentication
- Cloud deployment
- Streaming AI responses
