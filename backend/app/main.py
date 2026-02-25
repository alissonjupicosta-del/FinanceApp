from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base

import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Importa todos os models para que o SQLAlchemy os reconheça
from app.models.user import User
from app.models.profile import Profile
from app.models.salary import Salary
from app.models.payment_method import PaymentMethod
from app.models.expense import Expense

# Cria as tabelas no banco de dados
try:
    Base.metadata.create_all(bind=engine)
    logger.info("Tabelas verificadas/criadas com sucesso no banco de dados.")
except Exception as e:
    logger.error(f"Erro ao conectar ou criar tabelas no banco de dados: {e}")
    logger.error("VERIFIQUE SE A SUA SENHA FOI DIGITADA CORRETAMENTE NO RENDER (SEM OS COLCHETES [])")
    # Não vamos dar raise para não crashar o Docker instantaneamente, permitindo ver os logs

app = FastAPI(
    title="Controle Financeiro Pessoal API",
    description="API para gestão de despesas e receitas pessoais e de casais.",
    version="1.0.0"
)

# Configurar CORS (permitir requests do frontend local)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.routers import auth, profile, salaries, payment_methods, expenses, dashboard

app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(salaries.router)
app.include_router(payment_methods.router)
app.include_router(expenses.router)
app.include_router(dashboard.router)

@app.get("/")
def root():
    return {"message": "API de Controle Financeiro rodando com sucesso."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
