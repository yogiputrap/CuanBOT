from pydantic import BaseModel, Field
from typing import Optional, List, Literal
from datetime import datetime


class AmountInfo(BaseModel):
    value: float
    currency: str = "IDR"


class TransactionData(BaseModel):
    type: Literal["expense", "income"]
    amount: AmountInfo
    date: str
    time: str
    description: str
    counterparty: str = ""
    payment_method: str = ""
    category: str = "auto"
    tags: List[str] = Field(default_factory=list)
    raw_text: str


class AnalysisInfo(BaseModel):
    need_classifier: bool = False
    need_forecast: bool = False
    need_anomaly_check: bool = False
    forecast_horizon_days: int = 0
    insights_md: str = ""


class BackendPayload(BaseModel):
    intent: str
    confidence: float
    channel: str
    transaction: Optional[TransactionData] = None
    analysis: AnalysisInfo = Field(default_factory=AnalysisInfo)
    clarifications: List[str] = Field(default_factory=list)
    errors: List[str] = Field(default_factory=list)


class DualOutput(BaseModel):
    assistant_view: str
    backend_payload: BackendPayload
