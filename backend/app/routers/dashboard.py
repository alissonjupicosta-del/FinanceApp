from typing import Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.expense import Expense
from app.models.salary import Salary
from app.models.profile import Profile
from app.schemas.user import UserResponse

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("")
def get_dashboard(month: str, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    # 1. Receita (Salário no mês)
    salaries = db.query(Salary).filter(
        Salary.user_id == current_user.id,
        Salary.start_month <= month,
        Salary.active == True
    ).all()
    total_income = sum(s.amount for s in salaries)

    # 2. Despesa Total
    expenses = db.query(Expense).filter(
        Expense.user_id == current_user.id,
        Expense.competence_month == month
    ).all()
    
    total_expense = sum(e.amount for e in expenses)
    saldo = total_income - total_expense

    # 3. Abertas vs Pagas
    paid_expense = sum(e.amount for e in expenses if e.status == "paid")
    open_expense = total_expense - paid_expense

    # 4. Por Categoria
    by_category = {}
    for e in expenses:
        by_category[e.category] = by_category.get(e.category, 0) + e.amount

    # 5. Comparativo por pessoa
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    by_person = {"A": 0, "B": 0, "single": 0}
    for e in expenses:
        if e.person in by_person:
            by_person[e.person] += e.amount
        else:
            by_person[e.person] = e.amount # fallback se salvar nome diferente, usar chaves padrão do front
            
    # Comparativo por pessoa de receitas
    income_by_person = {"A": 0, "B": 0, "single": 0}
    for s in salaries:
        if s.person in income_by_person:
            income_by_person[s.person] += s.amount

    return {
        "month": month,
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": saldo,
        "open_expenses": open_expense,
        "paid_expenses": paid_expense,
        "expenses_by_category": by_category,
        "expenses_by_person": by_person,
        "income_by_person": income_by_person,
        "profile_mode": profile.mode if profile else "individual"
    }
