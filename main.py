from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.core.agent import responder

app = FastAPI(title="LLM-61")


class ChatRequest(BaseModel):
    session_id: str
    pergunta: str


class ChatResponse(BaseModel):
    resposta: str


@app.get("/")
async def root():
    return {"status": "ok", "message": "LLM-61 online"}


@app.post("/chat", response_model=ChatResponse)
async def chat(data: ChatRequest):
    try:
        resposta = await responder(
            session_id=data.session_id,
            pergunta=data.pergunta
        )
        return ChatResponse(resposta=resposta)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))