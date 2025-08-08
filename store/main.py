# Arquivo: store/main.py

from fastapi import FastAPI
from store.controllers.product import router as product_router

# Cria a instância principal da aplicação FastAPI
app = FastAPI(
    title="Minha Nova Store API",
    version="1.0.0"
)

# Inclui as rotas do seu controller de produtos na aplicação
app.include_router(product_router, prefix="/products")