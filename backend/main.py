from fastapi import FastAPI
from schemas import Transaction

app = FastAPI(title="FinSight AI")

transactions = []


@app.get("/")
def home():
    return {"message": "Welcome to FinSight AI"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/transactions")
def create_transaction(transaction: Transaction):
    transactions.append(transaction)
    return transaction


@app.get("/transactions")
def get_transactions():
    return transactions