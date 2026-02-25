from sqlalchemy.orm import Session
from app.models.payment_method import PaymentMethod
from app.schemas.payment_method import PaymentMethodCreate

def create_payment_method(db: Session, user_id: int, pm_in: PaymentMethodCreate):
    db_pm = PaymentMethod(user_id=user_id, **pm_in.model_dump())
    db.add(db_pm)
    db.commit()
    db.refresh(db_pm)
    return db_pm

def get_payment_methods(db: Session, user_id: int):
    return db.query(PaymentMethod).filter(PaymentMethod.user_id == user_id).all()
