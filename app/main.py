from fastapi import FastAPI

app = FastAPI(title="ZapCobra API")


@app.get("/health")
def health():
    return {"status": "ok"}
