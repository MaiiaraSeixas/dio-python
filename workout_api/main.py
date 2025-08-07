# Este arquivo é a entrada principal da nossa API.

from fastapi import FastAPI
from workout_api.routers import api_router
from fastapi_pagination import add_pagination

app = FastAPI(title='BibliotecaAPI')
app.include_router(api_router, prefix='/v1')

# Adicionamos a paginação para todas as rotas
add_pagination(app)