from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.schemas.expense import ExpenseCreate, ExpenseResponse, ExpenseUpdate
from app.schemas.user import UserResponse
from app.services.expense_service import create_expense, update_expense_status
from app.models.expense import Expense

router = APIRouter(prefix="/expenses", tags=["expenses"])

@router.get("", response_model=List[ExpenseResponse])
def read_expenses(
    month: Optional[str] = None, 
    status: Optional[str] = None, 
    category: Optional[str] = None, 
    person: Optional[str] = None, 
    current_user: UserResponse = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    query = db.query(Expense).filter(Expense.user_id == current_user.id)
    if month:
        query = query.filter(Expense.competence_month == month) # Exact match for YYYY-MM
    if status:
        query = query.filter(Expense.status == status)
    if category:
        query = query.filter(Expense.category == category)
    if person:
        query = query.filter(Expense.person == person)
        
    return query.order_by(Expense.expense_date.desc()).all()

@router.post("", response_model=List[ExpenseResponse])
def add_expense(expense_in: ExpenseCreate, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    return create_expense(db, expense_in, current_user.id)

@router.put("/{expense_id}", response_model=ExpenseResponse)
def edit_expense(expense_id: int, expense_update: ExpenseUpdate, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    db_exp = db.query(Expense).filter(Expense.id == expense_id, Expense.user_id == current_user.id).first()
    if not db_exp:
        raise HTTPException(status_code=404, detail="Despesa não encontrada")
    
    update_data = expense_update.model_dump(exclude_unset=True)
    for key, val in update_data.items():
        setattr(db_exp, key, val)
    db.commit()
    db.refresh(db_exp)
    return db_exp

@router.patch("/{expense_id}/mark-paid", response_model=ExpenseResponse)
def edit_expense_paid(expense_id: int, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    db_exp = update_expense_status(db, expense_id, current_user.id, "paid")
    if not db_exp:
        raise HTTPException(status_code=404, detail="Despesa não encontrada")
    db_exp.paid_at = datetime.utcnow()
    db.commit()
    return db_exp

@router.patch("/{expense_id}/mark-open", response_model=ExpenseResponse)
def edit_expense_open(expense_id: int, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    db_exp = update_expense_status(db, expense_id, current_user.id, "open")
    if not db_exp:
        raise HTTPException(status_code=404, detail="Despesa não encontrada")
    db_exp.paid_at = None
    db.commit()
    return db_exp

@router.delete("/{expense_id}")
def remove_expense(expense_id: int, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    db_exp = db.query(Expense).filter(Expense.id == expense_id, Expense.user_id == current_user.id).first()
    if not db_exp:
        raise HTTPException(status_code=404, detail="Despesa não encontrada")
    db.delete(db_exp)
    db.commit()
    return {"ok": True}
