# Este arquivo é o "mapa" principal da nossa API.

from fastapi import APIRouter

# Importamos os controladores que criamos
from workout_api.livros.controller import router as livros_router
from workout_api.generos.controller import router as generos_router
from workout_api.editoras.controller import router as editoras_router

# Criamos um roteador principal
api_router = APIRouter()

# Aqui, conectamos cada balcão de atendimento (controller) ao nosso mapa principal,
# dando a eles um endereço (prefixo) e uma tag para organizar na documentação.
api_router.include_router(livros_router, prefix='/livros', tags=['livros'])
api_router.include_router(generos_router, prefix='/generos', tags=['generos'])
api_router.include_router(editoras_router, prefix='/editoras', tags=['editoras'])