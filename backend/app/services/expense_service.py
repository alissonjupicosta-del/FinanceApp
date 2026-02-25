import uuid
from typing import List
from sqlalchemy.orm import Session
from datetime import date
from app.models.expense import Expense
from app.models.payment_method import PaymentMethod
from app.schemas.expense import ExpenseCreate, ExpenseUpdate

def add_months_to_competence(competence_str: str, months_to_add: int) -> str:
    year, month = map(int, competence_str.split('-'))
    total_months = month - 1 + months_to_add
    new_year = year + total_months // 12
    new_month = total_months % 12 + 1
    return f"{new_year:04d}-{new_month:02d}"

def calculate_competence(expense_date: date, payment_method: PaymentMethod, manual_competence: str) -> str:
    if payment_method and payment_method.type == 'credit_card' and payment_method.closing_day:
        comp_base = f"{expense_date.year:04d}-{expense_date.month:02d}"
        if expense_date.day > payment_method.closing_day:
            return add_months_to_competence(comp_base, 1)
        return comp_base
    return manual_competence

def create_expense(db: Session, expense_in: ExpenseCreate, user_id: int) -> List[Expense]:
    payment_method = None
    if expense_in.payment_method_id:
        payment_method = db.query(PaymentMethod).filter(PaymentMethod.id == expense_in.payment_method_id).first()
    
    base_competence = calculate_competence(expense_in.expense_date, payment_method, expense_in.competence_month)
    created_expenses = []

    if expense_in.installments_total and expense_in.installments_total > 1:
        group_id = str(uuid.uuid4())
        total_installments = expense_in.installments_total
        installment_value = round(expense_in.amount / total_installments, 2)
        
        # Ajuste da primeira parcela para bater os centavos
        diff = round(expense_in.amount - (installment_value * total_installments), 2)
        first_installment_value = installment_value + diff

        for i in range(1, total_installments + 1):
            comp_month = add_months_to_competence(base_competence, i - 1)
            amt = first_installment_value if i == 1 else installment_value
            
            db_exp = Expense(
                user_id=user_id,
                title=f"{expense_in.title} ({i}/{total_installments})",
                category=expense_in.category,
                amount=amt,
                expense_date=expense_in.expense_date,
                competence_month=comp_month,
                status="open",
                person=expense_in.person,
                payment_method_id=expense_in.payment_method_id,
                installment_group_id=group_id,
                installment_number=i,
                installments_total=total_installments
            )
            db.add(db_exp)
            created_expenses.append(db_exp)
    else:
        db_exp = Expense(
            user_id=user_id,
            title=expense_in.title,
            category=expense_in.category,
            amount=expense_in.amount,
            expense_date=expense_in.expense_date,
            competence_month=base_competence,
            status="open",
            person=expense_in.person,
            payment_method_id=expense_in.payment_method_id
        )
        db.add(db_exp)
        created_expenses.append(db_exp)

    db.commit()
    for exp in created_expenses:
        db.refresh(exp)
    return created_expenses

def update_expense_status(db: Session, expense_id: int, user_id: int, status: str):
    db_exp = db.query(Expense).filter(Expense.id == expense_id, Expense.user_id == user_id).first()
    if db_exp:
        db_exp.status = status
        db.commit()
        db.refresh(db_exp)
    return db_exp
