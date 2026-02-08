from fastapi import FastAPI, UploadFile, File
from openai import OpenAI
import shutil
import uuid
import os
import base64
import json

from database import SessionLocal
from models import Exam
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from models import Exam

# cria tabelas automaticamente
Base.metadata.create_all(bind=engine)

app = FastAPI()
# Adiciona CORS para permitir que o React acesse o backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # para desenvolvimento, depois colocar a URL do frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


client = OpenAI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


PROMPT = """
Você é um dentista especialista em radiologia odontológica.

Analise cuidadosamente esta radiografia panorâmica.

Identifique TODOS os dentes visíveis usando numeração FDI.

Para cada dente informe:

- Condição principal:
  carie, canal, extracao ou saudavel
- Nível de confiança (0.0 a 1.0)
- Tratamento recomendado

Retorne EXCLUSIVAMENTE um JSON válido neste formato:

{
  "teeth": [
    {
      "tooth": "11",
      "condition": "carie",
      "confidence": 0.85,
      "treatment": "Restauração em resina composta"
    }
  ],
  "summary": "Resumo geral do caso",
  "plan": "Plano de tratamento completo"
}

REGRAS:

- NÃO escreva texto fora do JSON
- NÃO use markdown
- NÃO explique nada
- Use apenas: carie, canal, extracao, saudavel
"""


@app.post("/upload-xray")
async def upload_xray(file: UploadFile = File(...)):

    db = SessionLocal()

    try:
        # salva imagem
        ext = os.path.splitext(file.filename)[1] or ".jpg"
        filename = os.path.join(UPLOAD_DIR, f"{uuid.uuid4()}{ext}")

        with open(filename, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # base64
        with open(filename, "rb") as f:
            img_base64 = base64.b64encode(f.read()).decode()

        # OpenAI
        response = client.chat.completions.create(
    model="gpt-4.1",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": PROMPT
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{img_base64}"
                    }
                }
            ]
        }
    ]
)


        result_text = response.choices[0].message.content

        # converte JSON
        result_json = json.loads(result_text)

        # salva no banco
        exam = Exam(
            image=filename,
            result=json.dumps(result_json)
        )

        db.add(exam)
        db.commit()
        db.refresh(exam)

        return {
            "id": exam.id,
            "image": exam.image,
            "result": result_json
        }

    finally:
        db.close()


@app.get("/exams")
def list_exams():
    db = SessionLocal()
    exams = db.query(Exam).all()
    db.close()

    return exams
