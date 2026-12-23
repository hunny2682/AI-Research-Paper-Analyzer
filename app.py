from config import Config
import os
import uuid
# import pymupdf

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash
)
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

# Load API key before importing AI modules
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
load_dotenv()
print("GEMINI API KEY LOADED:", bool(os.getenv("GEMINI_API_KEY")))

# from modules.rag_pipeline import build_rag_index, rag_answer
from modules.pdf_extractor import extract_text
from modules.summarizer import summarize_paper
from modules.research_gap import find_research_gaps
from modules.chatbot import ask_question
from modules.paper_comparison import compare_papers


app = Flask(__name__)
app.config.from_object(Config)

UPLOAD_FOLDER = app.config["UPLOAD_FOLDER"]

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Stores the currently uploaded paper's text
current_paper_text = ""

chatbot_paper_text = ""
chatbot_uploaded_filename = ""

# chatbot_index = None
# chatbot_chunks = []



def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in app.config["ALLOWED_EXTENSIONS"]
    )


def get_pdf_text(pdf_path):
    pages = extract_text(pdf_path)
    return "\n".join(
        page["text"] for page in pages if page["text"].strip()
    )


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Dashboard
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# Upload and analyze paper

@app.route("/upload", methods=["POST"])
def upload():
    global current_paper_text

    if "pdf_file" not in request.files:
        flash("Please select a PDF file.")
        return redirect(url_for("home"))

    file = request.files["pdf_file"]

    if not file or file.filename == "":
        flash("No file selected.")
        return redirect(url_for("home"))

    if not allowed_file(file.filename):
        flash("Only PDF files are allowed.")
        return redirect(url_for("home"))

    filename = secure_filename(file.filename)
    unique_name = f"{uuid.uuid4().hex}_{filename}"
    pdf_path = os.path.join(UPLOAD_FOLDER, unique_name)

    try:
        file.save(pdf_path)

        current_paper_text = get_pdf_text(pdf_path)

        if not current_paper_text.strip():
            flash("No readable text found in this PDF.")
            return redirect(url_for("home"))

        summary = summarize_paper(current_paper_text)
        gaps = find_research_gaps(current_paper_text)

        return render_template(
            "analysis.html",
            summary=summary,
            gaps=gaps
        )

    except Exception as error:
        print("UPLOAD/ANALYSIS ERROR:", error)
        flash(f"Analysis failed: {error}")
        return redirect(url_for("home"))



# Analysis page
@app.route("/analysis")
def analysis():
    return render_template(
        "analysis.html",
        summary=None,
        gaps=None
    )



# Chatbot with rag functionality

# @app.route("/chatbot", methods=["GET", "POST"])
# def chatbot():

#     global chatbot_paper_text
#     global chatbot_uploaded_filename
#     global chatbot_index
#     global chatbot_chunks

#     answer = None

#     if request.method == "POST":

#         action = request.form.get("action", "ask")
#         print("CHATBOT ACTION:", action)
#         print("CHATBOT INDEX:", chatbot_index)
#         print("CHATBOT CHUNKS:", len(chatbot_chunks))

#         # PDF Upload
#         if action == "upload":

#             file = request.files.get("pdf_file")

#             if not file or file.filename == "":
#                 answer = "Please select a PDF file."

#             elif not allowed_file(file.filename):
#                 answer = "Only PDF files are allowed."

#             else:
#                 try:
#                     filename = secure_filename(file.filename)

#                     unique_name = f"{uuid.uuid4().hex}_{filename}"

#                     pdf_path = os.path.join(
#                         UPLOAD_FOLDER,
#                         unique_name
#                     )

#                     file.save(pdf_path)

#                     extracted_text = get_pdf_text(pdf_path)

#                     if not extracted_text.strip():
#                         answer = "No readable text found in this PDF."

#                     else:
#                         # Build RAG index
#                         new_index, new_chunks = build_rag_index(
#                             extracted_text
#                         )

#                         chatbot_paper_text = extracted_text
#                         chatbot_index = new_index
#                         chatbot_chunks = new_chunks
#                         chatbot_uploaded_filename = filename

#                         answer = "PDF uploaded and indexed successfully! You can now ask questions."

#                 except Exception as error:
#                     print("RAG UPLOAD ERROR:", error)
#                     answer = f"Upload failed: {error}"

#         # Ask Question
#         elif action == "ask":

#             question = request.form.get("question", "").strip()

#             if chatbot_index is None or not chatbot_chunks:
#                 answer = "Please upload a PDF in the chatbot first."

#             elif not question:
#                 answer = "Please enter a question."

#             else:
#                 try:
#                     answer = rag_answer(
#                         question,
#                         chatbot_index,
#                         chatbot_chunks
#                     )

#                 except Exception as error:
#                     print("RAG CHATBOT ERROR:", error)
#                     answer = f"Error: {error}"

#     return render_template(
#         "chatbot.html",
#         answer=answer,
#         uploaded_filename=chatbot_uploaded_filename
#     )
# Chatbot

@app.route("/chatbot", methods=["GET", "POST"])
def chatbot():

    global chatbot_paper_text
    global chatbot_uploaded_filename

    answer = None

    if request.method == "POST":
        print("FORM DATA:", request.form)
        print("FILES DATA:", request.files)

        action = request.form.get("action", "ask")
        print("ACTION:", action)
        print("PAPER LOADED:", bool(chatbot_paper_text))
        print("QUESTION:", request.form.get("question"))

        # PDF Upload
        if action == "upload":

            file = request.files.get("pdf_file")

            if not file or file.filename == "":
                answer = "Please select a PDF file."

            elif not allowed_file(file.filename):
                answer = "Only PDF files are allowed."

            else:
                try:
                    filename = secure_filename(file.filename)
                    unique_name = f"{uuid.uuid4().hex}_{filename}"
                    pdf_path = os.path.join(UPLOAD_FOLDER, unique_name)

                    file.save(pdf_path)

                    chatbot_paper_text = get_pdf_text(pdf_path)
                    print("EXTRACTED TEXT LENGTH:", len(chatbot_paper_text))
                    print("PAPER TEXT PREVIEW:", chatbot_paper_text[:200])

                    if not chatbot_paper_text.strip():
                        answer = "No readable text found in this PDF."
                    else:
                        chatbot_uploaded_filename = filename
                        answer = "PDF uploaded successfully! You can now ask questions."

                except Exception as error:
                    print("CHATBOT UPLOAD ERROR:", error)
                    answer = f"Upload failed: {error}"

        # Ask Question
        elif action == "ask":

            question = request.form.get("question", "").strip()

            if not chatbot_paper_text:
                answer = "Please upload a PDF first."

            elif not question:
                answer = "Please enter a question."

            else:
                try:
                    answer = ask_question(question, chatbot_paper_text)
                    print("CHATBOT ANSWER:", answer)

                except Exception as error:
                    print("CHATBOT ERROR:", error)
                    answer = f"Error: {error}"

    return render_template(
        "chatbot.html",
        answer=answer,
        uploaded_filename=chatbot_uploaded_filename
    )

# Compare two research papers
@app.route("/compare", methods=["GET", "POST"])
def compare():

    comparison = None

    if request.method == "POST":

        file1 = request.files.get("paper1")
        file2 = request.files.get("paper2")

        if (
            not file1 or not file2
            or not file1.filename
            or not file2.filename
        ):
            flash("Please upload both PDF files.")
            return redirect(url_for("compare"))

        if not allowed_file(file1.filename) or not allowed_file(file2.filename):
            flash("Only PDF files are allowed.")
            return redirect(url_for("compare"))

        path1 = os.path.join(
            UPLOAD_FOLDER,
            uuid.uuid4().hex + "_" + secure_filename(file1.filename)
        )

        path2 = os.path.join(
            UPLOAD_FOLDER,
            uuid.uuid4().hex + "_" + secure_filename(file2.filename)
        )

        file1.save(path1)
        file2.save(path2)

        try:
            text1 = get_pdf_text(path1)
            text2 = get_pdf_text(path2)

            comparison = compare_papers(text1, text2)

        except Exception as error:
            comparison = f"Comparison failed: {error}"

    return render_template(
        "compare.html",
        comparison=comparison
    )


if __name__ == "__main__":
    app.run(debug=True)
