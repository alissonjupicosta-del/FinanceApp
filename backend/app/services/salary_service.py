from sqlalchemy.orm import Session
from app.models.salary import Salary
from app.schemas.salary import SalaryCreate

def create_salary(db: Session, user_id: int, salary_in: SalaryCreate):
    db_salary = Salary(user_id=user_id, **salary_in.model_dump())
    db.add(db_salary)
    db.commit()
    db.refresh(db_salary)
    return db_salary
