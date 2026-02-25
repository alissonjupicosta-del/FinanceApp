from pydantic import BaseModel
from typing import Optional

class PaymentMethodBase(BaseModel):
    name: str
    type: str # "cash", "pix", "debit", "credit_card", "boleto", "other"
    due_day: Optional[int] = None
    closing_day: Optional[int] = None

class PaymentMethodCreate(PaymentMethodBase):
    pass

class PaymentMethodUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    due_day: Optional[int] = None
    closing_day: Optional[int] = None

class PaymentMethodResponse(PaymentMethodBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True
