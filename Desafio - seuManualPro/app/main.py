from fastapi import FastAPI
from app.routes import manutencao, material
from app.database.core import Base, engine

# Criar tabelas
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Manutenção e Materiais",
    description="API para gerenciamento de manutenções e materiais",
    version="1.0.0"
)

# Incluir rotas
app.include_router(manutencao.router)
app.include_router(material.router)


@app.get("/")
def root():
    return {
        "message": "API de Manutenção e Materiais",
        "docs": "/docs",
        "redoc": "/redoc"
    }