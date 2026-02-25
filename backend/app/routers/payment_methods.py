from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.schemas.payment_method import PaymentMethodCreate, PaymentMethodResponse, PaymentMethodUpdate
from app.schemas.user import UserResponse
from app.services.payment_method_service import create_payment_method, get_payment_methods
from app.models.payment_method import PaymentMethod

router = APIRouter(prefix="/payment-methods", tags=["payment-methods"])

@router.get("", response_model=List[PaymentMethodResponse])
def read_payment_methods(current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    return get_payment_methods(db, current_user.id)

@router.post("", response_model=PaymentMethodResponse)
def add_payment_method(pm_in: PaymentMethodCreate, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    return create_payment_method(db, current_user.id, pm_in)

@router.put("/{pm_id}", response_model=PaymentMethodResponse)
def edit_payment_method(pm_id: int, pm_update: PaymentMethodUpdate, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    db_pm = db.query(PaymentMethod).filter(PaymentMethod.id == pm_id, PaymentMethod.user_id == current_user.id).first()
    if not db_pm:
        raise HTTPException(status_code=404, detail="Forma de pagamento não encontrada")
    
    update_data = pm_update.model_dump(exclude_unset=True)
    for key, val in update_data.items():
        setattr(db_pm, key, val)
    db.commit()
    db.refresh(db_pm)
    return db_pm

@router.delete("/{pm_id}")
def delete_payment_method(pm_id: int, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    db_pm = db.query(PaymentMethod).filter(PaymentMethod.id == pm_id, PaymentMethod.user_id == current_user.id).first()
    if not db_pm:
        raise HTTPException(status_code=404, detail="Forma de pagamento não encontrada")
    db.delete(db_pm)
    db.commit()
    return {"ok": True}
