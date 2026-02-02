import pymongo
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

class Quest_DB:
    def __init__(self):
        self.client = pymongo.MongoClient(os.getenv("MONGO_URI"))
        self.db = self.client["quests_db"] # Nome do banco
        self.collection = self.db["active_quests"] # Nome da coleção

    def salvar_missao(self, dados):
        # Evita duplicatas: só salva se não existir uma missão com esse título
        if not self.collection.find_one({"titulo": dados["titulo"]}):
            dados["data_registro"] = datetime.now()
            self.collection.insert_one(dados)
            return True
        return False

    def pegar_todas(self):
        # Busca todas as missões. O {"_id": 0} retira o ID do Mongo que causa erro no FastAPI
        return list(self.collection.find({}, {"_id": 0}))