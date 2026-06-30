from pydantic import BaseModel
from typing import List

class Transaction(BaseModel):
    transaction_id: str
    sender: str
    receiver: str
    amount: float
    country: str
    timestamp: str

class AnalysisRequest(BaseModel):
    transactions: List[Transaction]

class SARReport(BaseModel):
    summary: str
    risk_level: str
    suspicious_transactions: List[str]