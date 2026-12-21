from fastapi import FastAPI
from sqlalchemy import text

from app.database import engine

app = FastAPI(title="ZapCobra API")


@app.get("/health")
def health():
    with engine.connect() as conn:
        conn.execute(text("select 1"))
    return {"status": "ok", "banco": "conectado"}