from sqlalchemy import Column, Integer, String, ForeignKey, Float, Date, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.core.database import Base

class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String, nullable=False)
    category = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    expense_date = Column(Date, nullable=False)
    competence_month = Column(String, nullable=False) # YYYY-MM
    status = Column(String, default="open") # "open", "paid"
    paid_at = Column(DateTime, nullable=True)
    person = Column(String) # "A", "B", "single"
    payment_method_id = Column(Integer, ForeignKey("payment_methods.id"), nullable=True)
    
    # Campos para parcelamento
    installment_group_id = Column(String, nullable=True) # UUID compartilhado entre parcelas
    installment_number = Column(Integer, nullable=True) # 1, 2, 3
    installments_total = Column(Integer, nullable=True) # 5
    
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="expenses")
    payment_method = relationship("PaymentMethod", back_populates="expenses")
