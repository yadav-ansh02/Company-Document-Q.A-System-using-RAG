# Company Document Q&A System using RAG

## Overview

This project is a basic **Retrieval-Augmented Generation (RAG)** application built using Python, Google Gemini API, and NumPy.

It allows users to ask questions about a company document and generates relevant answers based on its content.

Instead of sending the entire document directly to the LLM, the application divides the document into smaller chunks, converts them into embeddings, and retrieves the most relevant chunk using cosine similarity. The retrieved information is then passed to the Gemini model to generate an answer.

## How It Works

The application follows these steps:

1. **Document Loading:** Reads company information from `company_document.txt`.
2. **Text Chunking:** Splits the document into smaller chunks of 500 words with an overlap of 50 words.
3. **Embedding Generation:** Converts each document chunk into numerical vectors using Google's `gemini-embedding-001` model.
4. **Question Embedding:** Converts the user's question into an embedding using the same model.
5. **Similarity Search:** Calculates cosine similarity between the question embedding and document embeddings.
6. **Context Retrieval:** Selects the document chunk with the highest similarity score.
7. **Answer Generation:** Sends the retrieved context and question to the Gemini model to generate a relevant response.

## Tech Stack

- **Python** – Core programming language
- **Google Gemini API** – Text embeddings and answer generation
- **NumPy** – Vector operations and cosine similarity
- **RAG** – Retrieval-Augmented Generation

## Project Structure

```text
company-document-rag/
│
├── company_document.txt   # Source company document
├── company_policy.py      # Main RAG implementation
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <https://github.com/yadav-ansh02/Company-Document-Q.A-System-using-RAG.git>
cd company-document-rag
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Google Gemini API Key

Set your Gemini API key as an environment variable.

PowerShell:

```powershell
$env:GOOGLE_API_KEY="your_api_key"
```

### 5. Run the Project

```bash
python company_policy.py
```

## Example

**Input Question:**

"What is the process for resignation from the company?"

**Application Workflow:**

- Converts the question into an embedding.
- Compares it with the company document embeddings.
- Retrieves the most relevant text chunk.
- Passes the retrieved context to Gemini.
- Generates an answer based on the retrieved information.

## Current Limitations

- Retrieves only one most relevant document chunk.
- Supports a single text document.
- Generates embeddings every time the script runs.
- Uses basic cosine similarity instead of a vector database.
- Does not include a web interface or API endpoint.

## Future Improvements

- Implement Top-K document retrieval.
- Integrate FAISS or ChromaDB for vector storage and similarity search.
- Support multiple PDF, DOCX, and TXT documents.
- Store embeddings to avoid regenerating them on every execution.
- Build a REST API using FastAPI.
- Develop a user interface using Streamlit.

## Learning Objective

The main objective of this project is to understand the fundamentals of RAG, including document chunking, embedding generation, semantic similarity search, context retrieval, and LLM-based answer generation.

**Author**

Ansh Yadav
Email:yadav.ansh.0224@gmail.com
GitHub: https://github.com/yadav-ansh02