from pydantic import BaseModel
from typing import Optional

class SalaryBase(BaseModel):
    person: str
    amount: float
    start_month: str
    active: bool = True

class SalaryCreate(SalaryBase):
    pass

class SalaryUpdate(BaseModel):
    person: Optional[str] = None
    amount: Optional[float] = None
    start_month: Optional[str] = None
    active: Optional[bool] = None

class SalaryResponse(SalaryBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True
