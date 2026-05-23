from fastapi import FastAPI
from pydantic import BaseModel
from rag.chain import get_chain

app = FastAPI()
chain = get_chain()

class ChatRequest(BaseModel):
    question: str

@app.post("/chat")
async def chat(req: ChatRequest):
    response = chain.invoke(req.question)
    return {"answer": response}

@app.get("/health")
async def health():
    return {"status": "ok"}