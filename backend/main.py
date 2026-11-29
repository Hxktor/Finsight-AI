from fastapi import FastAPI

app = FastAPI(title="FinSight AI")


@app.get("/")
def home():
    return {"message": "Welcome to FinSight AI"}


@app.get("/health")
def health():
    return {"status": "healthy"}