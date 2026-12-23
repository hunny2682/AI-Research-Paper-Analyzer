
import os
import time
from dotenv import load_dotenv
from google import genai

# Load environment variables
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(BASE_DIR, ".env")

load_dotenv(ENV_PATH)

# Read Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Create Gemini client
client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_response(prompt, system_instruction=None):

    max_attempts = 3

    for attempt in range(max_attempts):

        try:
            print(f"GEMINI REQUEST: Attempt {attempt + 1}")

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config={
                    "system_instruction": system_instruction or
                    "You are an expert academic research paper assistant.",
                    "temperature": 0.3,
                }
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response.")

            print("GEMINI RESPONSE RECEIVED!")
            return response.text

        except Exception as error:

            error_message = str(error)

            print("GEMINI API ERROR:", error_message)

            # Retry only temporary server errors
            if "503" in error_message or "UNAVAILABLE" in error_message:

                if attempt < max_attempts - 1:
                    wait_time = 2 ** (attempt + 1)

                    print(f"Retrying after {wait_time} seconds...")
                    time.sleep(wait_time)
                    continue

            raise

