# AI Research Paper Analyzer

An AI-powered web application designed to simplify academic research by analyzing research papers, generating summaries, identifying research gaps, and answering user queries through an AI chatbot.

## Features

- **PDF Upload:** Upload academic research papers in PDF format.
- **AI Summarization:** Generate concise summaries of research papers.
- **Research Gap Identification:** Identify potential research gaps and unexplored areas.
- **AI Chatbot:** Ask questions and receive AI-generated responses.
- **Paper Comparison:** Compare research papers to understand their similarities and differences.

## Tech Stack

- **Programming Language:** Python
- **Backend:** Flask
- **AI Model:** Google Gemini API
- **PDF Processing:** PyMuPDF
- **Frontend:** HTML, CSS, JavaScript
- **Configuration:** Python dotenv

## Architecture & Performance Optimization

The project initially explored a Retrieval-Augmented Generation (RAG) architecture using:

- **Sentence Transformers:** `all-MiniLM-L6-v2` for generating text embeddings.
- **FAISS:** For vector storage and similarity-based retrieval.
- **RAG Pipeline:** For retrieving relevant research paper content.

The local Transformer-based embedding and RAG pipeline is currently disabled to reduce model-loading overhead and improve performance on resource-constrained systems.

The current implementation uses the Google Gemini API for AI-powered paper analysis and chatbot functionality.

## Future Scope

The application can be enhanced by reintegrating the Transformer-based embedding and RAG pipeline.

Planned improvements include:

- Semantic search across uploaded research papers.
- Context-aware document retrieval.
- Retrieval-Augmented Generation for document-grounded chatbot responses.
- Hybrid architecture combining Sentence Transformers, FAISS, and Gemini API.
- Improved scalability and research paper comparison capabilities.

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/hunny2682/AI-Research-Paper-Analyzer.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Research-Paper-Analyzer
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual `.env` file or API key to GitHub.

### 5. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Project Structure

```text
AI-Research-Paper-Analyzer/
│
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── database/
│
├── modules/
│   ├── chatbot.py
│   ├── gemini_client.py
│   ├── pdf_extractor.py
│   ├── research_gap.py
│   ├── summarizer.py
│   └── ...
│
├── static/
│   ├── css/
│   └── js/
│
└── templates/
    ├── index.html
    ├── analysis.html
    ├── chatbot.html
    ├── compare.html
    └── dashboard.html
```

## Author

**Hunny Singh**

GitHub: [hunny2682](https://github.com/hunny2682)

---

*Built to make academic research analysis easier and more accessible through AI.*