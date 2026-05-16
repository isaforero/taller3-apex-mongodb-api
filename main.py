from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient
from datetime import datetime
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Para Render usaremos variables de entorno.
# Así no dejamos usuario ni contraseña escritos en GitHub.
MONGO_URI = os.environ.get("MONGO_URI")
MONGO_DB = os.environ.get("MONGO_DB")

if not MONGO_URI:
    raise ValueError("Falta configurar la variable de entorno MONGO_URI")

if not MONGO_DB:
    raise ValueError("Falta configurar la variable de entorno MONGO_DB")

client = MongoClient(MONGO_URI)
db = client[MONGO_DB]


@app.get("/")
def inicio():
    return {"estado": "API funcionando correctamente"}


@app.get("/bares/{bar_id}/comentarios")
def get_comentarios(bar_id: int):
    comentarios = list(
        db["comentarios_bares"].find(
            {"bar_id": bar_id},
            {"_id": 0}
        )
    )
    return comentarios


@app.post("/bares/{bar_id}/comentarios")
def post_comentario(bar_id: int, datos: dict):
    datos["bar_id"] = bar_id
    datos["fecha"] = datetime.now().isoformat()

    db["comentarios_bares"].insert_one(datos)

    return {"mensaje": "Comentario guardado"}


@app.get("/bares/{bar_id}/eventos")
def get_eventos(bar_id: int):
    eventos = list(
        db["eventos"].find(
            {"bar_id": bar_id},
            {"_id": 0}
        )
    )
    return eventos


@app.post("/bares/{bar_id}/eventos")
def post_evento(bar_id: int, datos: dict):
    datos["bar_id"] = bar_id
    datos["fecha_creacion"] = datetime.now().isoformat()

    db["eventos"].insert_one(datos)

    return {"mensaje": "Evento guardado"}