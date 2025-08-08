# Arquivo: tests/conftest.py
import asyncio
import pytest
from httpx import AsyncClient
from store.main import app
from store.db.mongo import db_client


@pytest.fixture(scope="session")
def event_loop():
    """Cria um laço de eventos para a sessão de testes."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
async def client() -> AsyncClient:
    """Cria um cliente assíncrono para testes HTTP."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture(autouse=True)
async def clear_collections():
    """Limpa a coleção de produtos antes e depois de cada teste."""
    # Corrige o erro chamando .get() no db_client antes de .get_database()
    if "products" in await db_client.get().get_database().list_collection_names():
        await db_client.get().get_database()["products"].delete_many({})