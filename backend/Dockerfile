# Usa uma imagem oficial limpa e recente do Python
FROM python:3.11-slim

# Impede o Python de gerar arquivos .pyc e não foca saída no buffer
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Define o diretório de trabalho padrão dentro do container
WORKDIR /code

# Copia e instala as dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código-fonte da aplicação
COPY . .

# Expõe a porta que o Uvicorn irá rodar
EXPOSE 8000

# Executa o uvicorn com a aplicação (via arquivo script para ser fácil de manter e escalar, ou direto no comando CMD).
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers"]
