from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

client: AsyncIOMotorClient = None
db = None

async def connect_db():
    global client, db
    client = AsyncIOMotorClient(settings.mongo_uri)
    db = client[settings.mongo_db]
    print(f"✅ MongoDB connected: {settings.mongo_db}")

async def close_db():
    if client:
        client.close()

def get_db():
    return db
