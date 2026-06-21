from flask import Blueprint, request, jsonify
from utils.pdf_extractor import extract_text_from_pdf
from utils.chunker import chunk_text
from utils.database import save_chunks, get_chunks, save_message, get_recent_messages
from utils.gemini_client import ask_gemini
from utils.retriever import find_relevant_chunk
import uuid

study_bp = Blueprint("study", __name__)

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

@study_bp.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return jsonify({"error": "no file uploaded"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "no file selected"}), 400

    if not file.filename.endswith(".pdf"):
        return jsonify({"error": "only PDF files are allowed"}), 400

    file.seek(0, 2)
    file_size = file.tell()
    file.seek(0)

    if file_size == 0:
        return jsonify({"error": "the uploaded file is empty"}), 400

    if file_size > MAX_FILE_SIZE:
        return jsonify({"error": "file too large. please upload a PDF under 10MB"}), 400

    text = extract_text_from_pdf(file)

    if not text:
        return jsonify({"error": "could not extract any text from this PDF. it may be a scanned image or corrupted file"}), 400

    if len(text.strip()) < 30:
        return jsonify({"error": "this PDF has very little readable text. try a different file"}), 400

    chunks = chunk_text(text)

    if len(chunks) == 0:
        return jsonify({"error": "no usable content found in this PDF"}), 400

    session_id = str(uuid.uuid4())
    save_chunks(session_id, chunks)

    return jsonify({
        "session_id": session_id,
        "chunk_count": len(chunks),
        "message": f"PDF processed into {len(chunks)} chunks"
    }), 200

@study_bp.route("/ask", methods=["POST"])
def ask():
    data = request.json

    if data is None:
        return jsonify({"error": "no data received"}), 400

    session_id = data.get("session_id", "")
    question = data.get("question", "").strip()

    if not session_id:
        return jsonify({"error": "session_id is required"}), 400

    if not question:
        return jsonify({"error": "question cannot be empty"}), 400

    if len(question) > 1000:
        return jsonify({"error": "question is too long. please shorten it"}), 400

    chunks = get_chunks(session_id)

    if not chunks:
        return jsonify({"error": "no document found for this session. upload a PDF first"}), 404

    relevant_chunk, match_score = find_relevant_chunk(question, chunks)
    history = get_recent_messages(session_id, limit=5)

    try:
        answer = ask_gemini(question, relevant_chunk, history)

        save_message(session_id, "user", question)
        save_message(session_id, "assistant", answer)

        return jsonify({
            "answer": answer,
            "session_id": session_id,
            "low_confidence": match_score == 0
        }), 200

    except Exception as e:
        print("gemini error:", e)
        error_str = str(e)
        if "UNAVAILABLE" in error_str or "503" in error_str:
            return jsonify({"error": "Gemini is currently busy. please try again in a moment"}), 503
        if "empty response" in error_str:
            return jsonify({"error": "received an empty response. please try rephrasing your question"}), 500
        return jsonify({"error": "could not get answer. please try again"}), 500