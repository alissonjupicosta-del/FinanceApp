from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.core.database import Base

class Salary(Base):
    __tablename__ = "salaries"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    person = Column(String) # "A", "B", "single"
    amount = Column(Float, nullable=False)
    start_month = Column(String, nullable=False) # "YYYY-MM"
    active = Column(Boolean, default=True)

    user = relationship("User", back_populates="salaries")
