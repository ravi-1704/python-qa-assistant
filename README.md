# Python Programming Q&A Assistant

## Overview

Python Programming Q&A Assistant is an AI-powered semantic search system designed to help data science and AI learners find relevant answers to Python programming questions.

The application uses Sentence Transformers to generate embeddings and FAISS for efficient similarity search over a Stack Overflow Python Questions & Answers dataset. Users can interact with the system through a FastAPI-based REST API.

---

## Problem Statement

Learners often spend significant time searching through forums and documentation to find solutions to Python programming problems. This project provides a centralized question-answering system that retrieves the most relevant Stack Overflow answers based on the semantic meaning of a user's query.

---

## Dataset

**Dataset:** Stack Overflow Python Questions & Answers

**Source:**
https://www.kaggle.com/datasets/stackoverflow/pythonquestions

The dataset contains Python-related questions and answers collected from Stack Overflow. Questions and answers were merged and transformed into a searchable knowledge base for semantic retrieval.

---

## Tech Stack

### Backend

* FastAPI
* Uvicorn

### Machine Learning & NLP

* Sentence Transformers (`all-MiniLM-L6-v2`)
* Semantic Search

### Vector Search

* FAISS (Facebook AI Similarity Search)

### Data Processing

* Pandas

### Testing

* PyTest

---

## System Architecture

```text
User Question
      |
      
Sentence Transformer
      |
      
Question Embedding
      |
      
FAISS Similarity Search
      |
      
Top Relevant Documents
      |
      
Answer Returned to User
```

---

## Project Structure

```text
python-qa-assistant/
│
├── app/
│   ├── main.py
│   ├── rag.py
│   ├── create_dataset.py
│   └── create_index.py
│
├── data/
│   ├── Questions.csv
│   ├── Answers.csv
│   ├── python_qa_dataset.csv
│   ├── faiss_index.bin
│   └── documents.pkl
│
├── tests/
│
├── README.md
├── requirements.txt
└── .env.example
```

---

## Data Processing Pipeline

1. Load Stack Overflow Questions dataset.
2. Load Stack Overflow Answers dataset.
3. Merge questions and answers using question identifiers.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings in a FAISS vector index.
6. Retrieve the most relevant documents for user queries.

---

## API Endpoints

### Health Check

**GET /health**

Response:

```json
{
  "status": "ok"
}
```

---

### Ask Question

**POST /ask**

Request:

```json
{
  "question": "What is list comprehension in Python?"
}
```

Response:

```json
{
  "question": "What is list comprehension in Python?",
  "answer": "Retrieved answer from the knowledge base"
}
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd python-qa-assistant
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create Dataset

```bash
python app/create_dataset.py
```

### Create FAISS Index

```bash
python app/create_index.py
```

### Run FastAPI Server

```bash
python -m uvicorn app.main:app --reload
```

---

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

## Testing

The API was tested using multiple Python-related queries including:

* What is list comprehension in Python?
* What is a lambda function?
* What is a generator expression?
* What is exception handling?
* What is a pandas DataFrame?
* What is the difference between a list and a tuple?
* What is a Python decorator?
* What is multithreading in Python?

The retrieved results were evaluated manually for relevance and correctness.

---

## Scalability Considerations

To support 100+ concurrent users, the following improvements can be implemented:

* Asynchronous FastAPI endpoints
* Redis-based caching
* Distributed vector databases (Pinecone, Qdrant, Weaviate)
* Docker containerization
* Load balancing
* Horizontal scaling with Kubernetes
* Response caching for frequently asked questions

---

## Future Improvements



- Integrate Gemini/OpenAI for true Retrieval-Augmented Generation (RAG)
- Add answer reranking
- Support conversational memory

---

## Author

**Ravi Singh**

Analytics Vidhya – AI Engineer Assessment
