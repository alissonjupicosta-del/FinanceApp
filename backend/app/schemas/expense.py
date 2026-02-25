from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

class ExpenseBase(BaseModel):
    title: str
    category: str
    amount: float
    expense_date: date
    competence_month: str # "YYYY-MM"
    status: str = "open" # "open" or "paid"
    person: str
    payment_method_id: Optional[int] = None
    
    # Adicionado para suportar criacao automatica de parcelas
    installments_total: Optional[int] = 1

class ExpenseCreate(ExpenseBase):
    pass

class ExpenseUpdate(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    amount: Optional[float] = None
    expense_date: Optional[date] = None
    competence_month: Optional[str] = None
    status: Optional[str] = None
    person: Optional[str] = None
    payment_method_id: Optional[int] = None

class ExpenseResponse(BaseModel):
    id: int
    user_id: int
    title: str
    category: str
    amount: float
    expense_date: date
    competence_month: str
    status: str
    paid_at: Optional[datetime] = None
    person: str
    payment_method_id: Optional[int] = None
    installment_group_id: Optional[str] = None
    installment_number: Optional[int] = None
    installments_total: Optional[int] = None
    created_at: datetime

    class Config:
        from_attributes = True
