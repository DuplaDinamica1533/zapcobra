from fastapi import FastAPI
from sqlalchemy import text

from app import models
from app.database import Base, engine
from app.routers import whatsapp

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ZapCobra API")
app.include_router(whatsapp.router)


@app.get("/health")
def health():
    with engine.connect() as conn:
        conn.execute(text("select 1"))
    return {"status": "ok", "banco": "conectado"}