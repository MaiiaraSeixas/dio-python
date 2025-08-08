# Arquivo: store/db/mongo.py

from motor.motor_asyncio import AsyncIOMotorClient
from store.core.config import settings
from bson.binary import UuidRepresentation

class MongoClient:
    def __init__(self) -> None:
        # Configura a representação do UUID para STANDARD
        self.client: AsyncIOMotorClient = AsyncIOMotorClient(
            settings.DATABASE_URL,
            uuidrepresentation='standard' # <-- Corrigido aqui
        )

    def get(self) -> AsyncIOMotorClient:
        return self.client

db_client = MongoClient()