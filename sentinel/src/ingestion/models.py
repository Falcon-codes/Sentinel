from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List

@dataclass
class Message:
    id: str
    source: str  # 'whatsapp', 'email', 'review'
    content: str
    timestamp: datetime
    sender_id: str
    metadata: dict
    
@dataclass
class CustomerProfile:
    id: str
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    sentiment_history: List[float] = None
    churn_risk: float = 0.0
