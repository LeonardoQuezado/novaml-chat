import os
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import BaseModel

from rag.chain import get_chain
from rag.csv_handler import get_csv_context, process_csv

CHROMA_PATH = "./chroma_db"


@asynccontextmanager
async def lifespan(app: FastAPI):
    if not os.path.exists(CHROMA_PATH):
        raise RuntimeError(
            "ChromaDB não encontrado. Execute 'python rag/ingest.py' primeiro."
        )
    app.state.chain = get_chain()
    yield


app = FastAPI(lifespan=lifespan)


class ChatRequest(BaseModel):
    question: str
    session_id: Optional[str] = None


@app.post("/chat")
async def chat(req: ChatRequest):
    csv_ctx = get_csv_context(req.session_id) if req.session_id else ""
    try:
        response = await app.state.chain.ainvoke({
            "question": req.question,
            "csv_context": csv_ctx or "",
        })
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Serviço de IA indisponível: {str(e)}")
    return {"answer": response}


@app.post("/upload-csv")
async def upload_csv(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Apenas arquivos .csv são aceitos.")
    content = await file.read()
    try:
        session_id, summary = process_csv(content)
    except Exception as e:
        raise HTTPException(status_code=422, detail=f"Erro ao processar CSV: {str(e)}")
    return {"session_id": session_id, "summary": summary}


@app.get("/health")
async def health():
    return {"status": "ok"}
