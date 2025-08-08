# Arquivo: store/usecases/product.py
# Implementação dos casos de uso para operações com produtos usando MongoDB

from typing import List, Optional
from uuid import UUID  # Para trabalhar com UUIDs
# Importações para integração com MongoDB assíncrono
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
import pymongo  # Para operações específicas do MongoDB
# Cliente de banco de dados configurado
from store.db.mongo import db_client
# Modelo de produto para o MongoDB
from store.models.product import ProductModel
# Schemas Pydantic para validação
from store.schemas.product import ProductIn, ProductOut, ProductUpdate, ProductUpdateOut
# Exceção personalizada
from store.core.exceptions import NotFoundException

class ProductUsecase:
    def __init__(self) -> None:
        """Inicializa o caso de uso com a conexão ao MongoDB."""
        # Obtém o cliente MongoDB assíncrono
        self.client: AsyncIOMotorClient = db_client.get()
        # Obtém a referência ao banco de dados
        self.database: AsyncIOMotorDatabase = self.client.get_database()
        # Obtém a coleção 'products' onde os dados serão armazenados
        self.collection = self.database.get_collection("products")

    async def create(self, body: ProductIn) -> ProductOut:
        """Cria um novo produto no MongoDB."""
        # Converte o schema de entrada em um modelo MongoDB
        product_model = ProductModel(**body.model_dump())
        # Insere o novo produto na coleção
        await self.collection.insert_one(product_model.model_dump())
        # Retorna o schema de saída com os dados do produto criado
        return ProductOut(**product_model.model_dump())

    async def get(self, id: UUID) -> ProductOut:
        """Obtém um produto pelo seu ID no MongoDB."""
        # Busca o produto pelo campo 'id' (não pelo _id padrão do MongoDB)
        result = await self.collection.find_one({"id": id})
        if not result:
            # Se não encontrado, lança exceção
            raise NotFoundException(message=f"Produto não encontrado com id: {id}")
        # Converte o documento MongoDB para o schema de saída
        return ProductOut(**result)

    async def query(
        self, 
        min_price: Optional[float] = None, 
        max_price: Optional[float] = None
    ) -> List[ProductOut]:
        """Consulta produtos com filtro opcional por faixa de preço."""
        # Query básica (todos os produtos)
        find_query = {}
        
        # Se ambos os filtros foram fornecidos, atualiza a query
        if min_price is not None and max_price is not None:
            find_query = {"price": {"$gt": min_price, "$lt": max_price}}
        
        # Retorna todos os produtos que correspondem à query
        # Usa async for para lidar com grandes conjuntos de dados
        return [ProductOut(**item) async for item in self.collection.find(find_query)]

    async def update(self, id: UUID, body: ProductUpdate) -> ProductUpdateOut:
        """Atualiza um produto existente no MongoDB."""
        # Busca e atualiza o documento em uma única operação atômica
        result = await self.collection.find_one_and_update(
            filter={"id": id},  # Filtra pelo ID do produto
            update={"$set": body.model_dump(exclude_none=True)},  # Atualiza apenas campos fornecidos
            return_document=pymongo.ReturnDocument.AFTER,  # Retorna o documento atualizado
        )
        if not result:
            # Se não encontrado, lança exceção
            raise NotFoundException(message=f"Produto não encontrado com id: {id}")
        # Retorna o produto atualizado
        return ProductUpdateOut(**result)

    async def delete(self, id: UUID) -> bool:
        """Remove um produto do MongoDB."""
        # Primeiro verifica se o produto existe
        product_found = await self.collection.find_one({"id": id})
        if not product_found:
            raise NotFoundException(message=f"Produto não encontrado com id: {id}")
        
        # Se encontrado, executa a exclusão
        result = await self.collection.delete_one({"id": id})
        # Retorna True se pelo menos um documento foi deletado
        return result.deleted_count > 0

# Instância global do caso de uso para ser injetada nos controllers
product_usecase = ProductUsecase()