import os
from datetime import date

import requests
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel


load_dotenv()  # Carrega o arquivo .env na pasta backend

NASA_API_KEY = os.getenv("NASA_API_KEY")

if not NASA_API_KEY:
    raise RuntimeError(
        "NASA_API_KEY não encontrado. Defina no arquivo .env dentro de 'backend'."
    )


class ApodResponse(BaseModel):
    date: str
    title: str
    explanation: str
    url: str
    media_type: str


app = FastAPI(title="NASA APOD - Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/apod", response_model=ApodResponse)
def get_apod(date_of_birth: date):
    """
    Retorna a imagem APOD da NASA para a data informada.
    Espera um parâmetro de query 'date_of_birth' no formato YYYY-MM-DD.
    """
    nasa_url = "https://api.nasa.gov/planetary/apod"
    params = {
        "api_key": NASA_API_KEY,
        "date": date_of_birth.strftime("%Y-%m-%d"),
    }

    try:
        response = requests.get(nasa_url, params=params, timeout=10)
    except requests.RequestException:
        raise HTTPException(
            status_code=503,
            detail="Não foi possível conectar à API da NASA. Tente novamente mais tarde.",
        )

    if response.status_code != 200:
        # Tenta extrair mensagem de erro da própria NASA
        try:
            data = response.json()
            message = data.get("msg") or data.get("error", {}).get("message")
        except Exception:
            message = None

        raise HTTPException(
            status_code=502,
            detail=message or "Erro ao buscar dados na API da NASA.",
        )

    data = response.json()

    # Alguns dias são vídeos (YouTube, etc.). Ainda retornamos, o frontend decide como exibir.
    result = ApodResponse(
        date=data.get("date", date_of_birth.strftime("%Y-%m-%d")),
        title=data.get("title", "Imagem do Dia da NASA"),
        explanation=data.get("explanation", ""),
        url=data.get("url", ""),
        media_type=data.get("media_type", "image"),
    )

    return JSONResponse(content=result.model_dump())


@app.get("/")
def healthcheck():
    return {"status": "ok", "message": "NASA APOD backend rodando."}

