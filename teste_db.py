import pymongo
import os
from dotenv import load_dotenv

load_dotenv()

uri = os.getenv("MONGO_URI")
client = pymongo.MongoClient(uri)

try:
    client.admin.command('ping')
    print("✅ Conexão com o MongoDB Atlas estabelecida com sucesso!")
except Exception as e:
    print(f"❌ Erro na conexão: {e}")