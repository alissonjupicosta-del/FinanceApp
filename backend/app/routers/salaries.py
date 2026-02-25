from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.schemas.salary import SalaryCreate, SalaryResponse, SalaryUpdate
from app.schemas.user import UserResponse
from app.services.salary_service import create_salary
from app.models.salary import Salary

router = APIRouter(prefix="/salaries", tags=["salaries"])

@router.get("", response_model=List[SalaryResponse])
def read_salaries(month: str = None, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    query = db.query(Salary).filter(Salary.user_id == current_user.id)
    if month:
        query = query.filter(Salary.start_month <= month)
    return query.all()

@router.post("", response_model=SalaryResponse)
def add_salary(salary_in: SalaryCreate, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    return create_salary(db, current_user.id, salary_in)

@router.put("/{salary_id}", response_model=SalaryResponse)
def edit_salary(salary_id: int, salary_in: SalaryUpdate, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    db_salary = db.query(Salary).filter(Salary.id == salary_id, Salary.user_id == current_user.id).first()
    if not db_salary:
        raise HTTPException(status_code=404, detail="Salário não encontrado")
    
    update_data = salary_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_salary, key, value)
    db.commit()
    db.refresh(db_salary)
    return db_salary

@router.delete("/{salary_id}")
def delete_salary(salary_id: int, current_user: UserResponse = Depends(get_current_user), db: Session = Depends(get_db)):
    db_salary = db.query(Salary).filter(Salary.id == salary_id, Salary.user_id == current_user.id).first()
    if not db_salary:
        raise HTTPException(status_code=404, detail="Salário não encontrado")
    db.delete(db_salary)
    db.commit()
    return {"ok": True}
