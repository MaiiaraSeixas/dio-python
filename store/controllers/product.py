# Arquivo: store/controllers/product.py
# Controlador para operações de produtos (endpoints da API)

from typing import List, Optional
from fastapi import APIRouter, Body, Depends, HTTPException, Path, status, Query
from pydantic import UUID4
from store.core.exceptions import NotFoundException

# Importa schemas de produtos
from store.schemas.product import ProductIn, ProductOut, ProductUpdate, ProductUpdateOut
# Importa a camada de casos de uso
from store.usecases.product import ProductUsecase

# Cria um roteador com tag para organização na documentação
router = APIRouter(tags=["products"])

# Endpoint para criação de produtos
@router.post(path="/", status_code=status.HTTP_201_CREATED)
async def post(
    body: ProductIn = Body(...),  # Dados do produto vindos do corpo da requisição
    usecase: ProductUsecase = Depends()  # Injeção de dependência do caso de uso
) -> ProductOut:  # Retorna o produto criado
    """Cria um novo produto no sistema."""
    return await usecase.create(body=body)

# Endpoint para obter um produto específico
@router.get(path="/{id}", status_code=status.HTTP_200_OK)
async def get(
    id: UUID4 = Path(alias="id"),  # ID do produto (validado como UUID4)
    usecase: ProductUsecase = Depends()  # Injeção de dependência
) -> ProductOut:  # Retorna o produto encontrado
    """Obtém detalhes de um produto específico pelo seu ID."""
    try:
        return await usecase.get(id=id)
    except NotFoundException as exc:
        # Converte exceção de negócio em resposta HTTP 404
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=exc.message)

# Endpoint para listagem de produtos com filtros
@router.get(path="/", status_code=status.HTTP_200_OK)
async def query(
    min_price: Optional[float] = Query(  # Filtro opcional de preço mínimo
        None, 
        examples=[5000.0],  # Exemplo para documentação
        description="Filtro por preço mínimo"
    ),
    max_price: Optional[float] = Query(  # Filtro opcional de preço máximo
        None, 
        examples=[8000.0],  # Exemplo para documentação
        description="Filtro por preço máximo"
    ),
    usecase: ProductUsecase = Depends()  # Injeção de dependência
) -> List[ProductOut]:  # Retorna lista de produtos
    """Lista produtos com opção de filtrar por faixa de preço."""
    return await usecase.query(min_price=min_price, max_price=max_price)

# Endpoint para atualização parcial de produtos
@router.patch(path="/{id}", status_code=status.HTTP_200_OK)
async def patch(
    id: UUID4 = Path(alias="id"),  # ID do produto a ser atualizado
    body: ProductUpdate = Body(...),  # Dados parciais de atualização
    usecase: ProductUsecase = Depends()  # Injeção de dependência
) -> ProductUpdateOut:  # Retorna o produto atualizado
    """Atualiza parcialmente um produto existente."""
    try:
        return await usecase.update(id=id, body=body)
    except NotFoundException as exc:
        # Converte exceção de negócio em resposta HTTP 404
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=exc.message)

# Endpoint para exclusão de produtos
@router.delete(path="/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete(
    id: UUID4 = Path(alias="id"),  # ID do produto a ser excluído
    usecase: ProductUsecase = Depends()  # Injeção de dependência
) -> None:  # Sem conteúdo na resposta (status 204)
    """Exclui um produto pelo seu ID."""
    try:
        await usecase.delete(id=id)
    except NotFoundException as exc:
        # Converte exceção de negócio em resposta HTTP 404
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=exc.message)