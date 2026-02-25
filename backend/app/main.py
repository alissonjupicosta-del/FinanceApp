from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base

# Cria as tabelas no banco de dados se elas não existirem
Base.metadata.create_all(bind=engine)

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
