from fastapi import FastAPI

app = FastAPI(title="cl.fgs.red API")

@app.get("/health")
def health():
    return {"status": "ok"}
