# Import all models here so Alembic can discover them
from app.core.database import Base
from app.models.user import User
from app.models.profile import Profile
from app.models.salary import Salary
from app.models.payment_method import PaymentMethod
from app.models.expense import Expense
