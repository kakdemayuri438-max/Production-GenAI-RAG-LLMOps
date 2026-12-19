import time
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag_chain import get_rag_chain

app = FastAPI(title="Production GenAI RAG API", version="1.0")
rag_chain = get_rag_chain()

class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    answer: str
    latency_seconds: float

@app.post("/ask", response_model=QueryResponse)
async def ask_question(request: QueryRequest):
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
    
    start_time = time.time()
    import time
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag_chain import get_rag_chain

app = FastAPI(title="Production GenAI RAG API", version="1.0")
rag_chain = get_rag_chain()

class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    answer: str
    latency_seconds: float

@app.post("/ask", response_model=QueryResponse)
async def ask_question(request: QueryRequest):
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
    
    start_time = time.time()
    answer = rag_chain.invoke(request.question)
    latency = round(time.time() - start_time, 2)
    
    return QueryResponse(answer=answer, latency_seconds=latency)