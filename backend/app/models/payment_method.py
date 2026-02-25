from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class PaymentMethod(Base):
    __tablename__ = "payment_methods"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    name = Column(String, nullable=False) # e.g. "Nubank", "Pix"
    type = Column(String, nullable=False) # "cash", "pix", "debit", "credit_card", "boleto", "other"
    due_day = Column(Integer, nullable=True) # 1-31
    closing_day = Column(Integer, nullable=True) # 1-31

    user = relationship("User", back_populates="payment_methods")
    expenses = relationship("Expense", back_populates="payment_method")
