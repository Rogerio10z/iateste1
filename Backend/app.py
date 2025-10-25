from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
import openai
from pydantic import BaseModel
from typing import List
import os

openai.api_key = "SUA_CHAVE_OPENAI"

app = FastAPI(title="SimulAI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    historico: List[dict]
    cargo: str
    nivel: str
    competencias: str
    modo: str
    input: str

@app.post("/chat")
async def chat(req: ChatRequest):
    prompt = (
        f"Você é um assistente de RH especializado em {req.modo}. "
        f"Cargo: {req.cargo} ({req.nivel}). Competências: {req.competencias}. "
        f"Usuário disse: {req.input}"
    )

    mensagens = req.historico + [{"role": "user", "content": prompt}]

    response = openai.ChatCompletion.create(
        model="gpt-4o",
        messages=mensagens,
        temperature=0.7,
        max_tokens=400
    )
    return {"resposta": response.choices[0].message.content}


@app.post("/upload")
async def upload_pdf(file: UploadFile):
    file_location = f"uploads/{file.filename}"
    with open(file_location, "wb") as f:
        f.write(await file.read())
    return {"message": f"Arquivo {file.filename} recebido com sucesso!"}
