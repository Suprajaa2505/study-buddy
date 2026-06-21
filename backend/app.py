from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os

load_dotenv()

if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY not found in .env file")

app = Flask(__name__)
CORS(app)

from utils.database import init_db
init_db()

from routes.study import study_bp
app.register_blueprint(study_bp)

if __name__ == "__main__":
    app.run(debug=True)