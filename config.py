
import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "development-secret-key"
    )

    UPLOAD_FOLDER = "uploads"

    MAX_CONTENT_LENGTH = 20 * 1024 * 1024

    ALLOWED_EXTENSIONS = {"pdf"}

    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
