from google import genai
import os
import time

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def ask_gemini(question, context, history, retries=3):
    history_text = ""
    for msg in history:
        speaker = "User" if msg["role"] == "user" else "Assistant"
        history_text += f"{speaker}: {msg['content']}\n"

    prompt = f"""
You are a study assistant. Answer the question below using the context from the document
and the conversation history together.

First, check if the current question is a follow-up to the conversation history
(for example, using words like "it", "that", "them", "this", or clearly continuing the same topic).

If the question IS a follow-up and the document context is weak, you may answer using
the conversation history, and say: "The document does not cover this specific point,
but based on our earlier discussion..."

If the question is a NEW topic, unrelated to the previous conversation, do NOT use the
conversation history to answer it. In that case, rely only on the document context.

If neither the document context nor a relevant part of the history contains the answer,
say clearly: "I could not find this in the uploaded document."

If the context includes a code example relevant to the question, include that example in your answer.

Conversation History:
{history_text}

Context from document:
{context}

Current Question:
{question}
"""

    last_error = None

    for attempt in range(retries):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash-lite",
                contents=prompt
            )

            if not response or not response.text:
                raise ValueError("empty response from Gemini")

            return response.text.strip()

        except Exception as e:
            last_error = e
            print(f"attempt {attempt + 1} failed:", e)
            if attempt < retries - 1:
                time.sleep(2)

    raise last_error