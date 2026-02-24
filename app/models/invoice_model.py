from dataclasses import dataclass
from datetime import datetime

@dataclass
class Invoice:
    id: int
    invoice_number: str
    created_at: datetime
    created_by_user_id: int
    total_amount: float
