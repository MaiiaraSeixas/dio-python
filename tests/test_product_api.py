# Arquivo: tests/test_product_api.py

from httpx import AsyncClient
from fastapi import status
from decimal import Decimal

# O Pytest irá encontrar o fixture 'client' automaticamente
# no arquivo conftest.py
async def test_create_product(client: AsyncClient):
    # Dados de entrada para o produto
    product_data = {
        "name": "Notebook",
        "quantity": 50,
        "price": "1500.00",
        "status": True
    }

    # Faz uma requisição POST para a rota de produtos
    response = await client.post("/products/", json=product_data)

    # Verifica se o código de status HTTP é 201 (Created)
    assert response.status_code == status.HTTP_201_CREATED

    # Converte a resposta JSON para um dicionário
    content = response.json()

    # Verifica se os dados retornados estão corretos,
    # ignorando os campos gerados automaticamente
    assert content["name"] == "Notebook"
    assert "id" in content
    assert "created_at" in content

async def test_delete_product_success(client: AsyncClient):
    # 1. Cria um produto para ser deletado
    product_data = {
        "name": "Produto a ser deletado",
        "quantity": 10,
        "price": "100.00",
        "status": True,
    }
    create_response = await client.post("/products/", json=product_data)
    product_id = create_response.json()["id"]

    # 2. Tenta deletar o produto
    delete_response = await client.delete(f"/products/{product_id}")

    # 3. Verifica se a deleção foi bem-sucedida (status 204 No Content)
    assert delete_response.status_code == status.HTTP_204_NO_CONTENT

    # 4. Tenta deletar o mesmo produto novamente para verificar o 404
    re_delete_response = await client.delete(f"/products/{product_id}")
    
    # 5. Verifica se a segunda tentativa retorna 404 Not Found
    assert re_delete_response.status_code == status.HTTP_404_NOT_FOUND

    # 6. Opcional: verifica se a mensagem de erro está correta
    assert re_delete_response.json() == {"detail": f"Produto não encontrado com id: {product_id}"}