import PyPDF2
import io

def extract_text_from_pdf(file):
    try:
        reader = PyPDF2.PdfReader(io.BytesIO(file.read()))

        if len(reader.pages) == 0:
            return ""

        text = ""
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted

        return text.strip()

    except Exception as e:
        print("PDF extraction error:", e)
        return ""