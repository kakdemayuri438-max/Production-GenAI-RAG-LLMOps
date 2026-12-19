# 🚀 Production GenAI RAG & LLM Observability Pipeline (LLMOps)

An end-to-end, containerized **Retrieval-Augmented Generation (RAG)** microservice built with **FastAPI**, **LangChain**, and **FAISS**, featuring real-time LLM observability, latency tracing, and automated hallucination guardrails.

---

## 🏗️ System Architecture

```text
[User Query] 
     │
     ▼
[FastAPI REST Endpoint (/ask)] ──► [Pydantic Input/Output Guardrails]
     │
     ▼
[FAISS Vector Store (Semantic Search)] ──► Retrieves Top-K Relevant Context
     │
     ▼
[LangChain Orchestrator + Groq LLM] ──► Grounded Prompt Enforcement
     │
     ├──► [LangSmith Observability] (Latency, Token Usage & Trace Logging)
     ▼
[Validated JSON Response]
```

---

## 📊 Performance Benchmarks & LLMOps Metrics

| Metric | Value | Tool / Method |
| :--- | :--- | :--- |
| **Vector Retrieval Latency** | `~120 ms` | FAISS Semantic Index |
| **End-to-End Response Time (P95)** | `~1.4 sec` | LangSmith Trace Monitoring |
| **Out-of-Context Hallucination** | `Blocked (0% Leakage)` | Grounded Prompt + `evaluate.py` |
| **Build & Deployment Verification** | `100% Automated` | Docker + GitHub Actions CI/CD |

---

## ✨ Key Production Features
* **Low-Latency Semantic Retrieval:** Uses FAISS vector indexing for fast context retrieval across ingested documents.
* **Hallucination Guardrails:** Strict prompt grounding combined with Pydantic schema validation and an automated evaluation suite (`evaluate.py`) ensures out-of-context queries are safely rejected.
* **End-to-End LLMOps Observability:** Integrated LangSmith tracing tracks token consumption, execution steps, and P95 response latency.
* **Automated CI/CD & Containerization:** Fully Dockerized environment with GitHub Actions CI verifying syntax and container builds on every commit.

---

## 🛠️ Tech Stack
* **Backend & API:** Python, FastAPI, Uvicorn, Pydantic
* **GenAI & Orchestration:** LangChain, Groq LLM, FAISS Vector Database
* **LLMOps & Observability:** LangSmith, Automated Evaluation Suite
* **DevOps & Deployment:** Docker, GitHub Actions CI/CD

---

## ⚡ Quick Start (Run Locally with Docker)

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Production-GenAI-RAG-LLMOps
   ```

2. **Configure environment variables:**
   ```bash
   cp .env.example .env
   # Add your API keys inside .env
   ```

3. **Build and run the Docker container:**
   ```bash
   docker build -t rag-llmops .
   docker run -p 8000:8000 --env-file .env rag-llmops
   ```

4. **Access Interactive Swagger UI:**
   Open `http://localhost:8000/docs` in your browser to test the inference endpoints.
