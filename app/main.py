from fastapi import FastAPI

app = FastAPI(title="GovGuide UAE (unofficial)")

@app.get("/health")
def health():
    return {"status": "ok"}
