from fastapi import FastAPI
from app.schemas import AnalysisRequest
from app.aml_agent import analyze_transactions
from app.sar_generator import generate_sar
from app.sanctions import is_sanctioned
from dotenv import load_dotenv
import os

load_dotenv()
app = FastAPI()

@app.post("/analyze")
def analyze(req: AnalysisRequest):
    transactions_text = [t.dict() for t in req.transactions]

    results = analyze_transactions(transactions_text)

    flagged = []
    for t in req.transactions:
        if is_sanctioned(t.sender) or is_sanctioned(t.receiver):
            flagged.append(t.transaction_id)

    sar = generate_sar(transactions_text)

    return {
        "analysis": results.content,
        "flagged_transactions": flagged,
        "sar": sar.content
    }