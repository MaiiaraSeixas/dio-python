# Arquivo: tests/test_filters.py

import pytest
from httpx import AsyncClient
from store.usecases.product import product_usecase
from tests.factories import products_data
from fastapi import status
from store.schemas.product import ProductIn # <--- Adicionado aqui

# Esta fixture irá inserir os produtos de teste no banco de dados antes
# de cada teste de filtro.
@pytest.fixture
async def setup_products():
    for product_data in products_data():
        product_in = ProductIn(**product_data)
        await product_usecase.create(body=product_in)

async def test_query_filter_price(client: AsyncClient, setup_products):
    # Teste para verificar se o filtro de preço funciona
    min_price = 5000
    max_price = 8000
    response = await client.get(f"/products/?min_price={min_price}&max_price={max_price}")
    
    assert response.status_code == status.HTTP_200_OK
    products = response.json()
    assert len(products) > 0
    
    for product in products:
        assert float(product['price']) > min_price and float(product['price']) < max_price