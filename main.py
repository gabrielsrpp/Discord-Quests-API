from fastapi import FastAPI, HTTPException
from database import Quest_DB

app = FastAPI(title="Discord Quests API")
db = Quest_DB()

@app.get("/")
def home():
    return {"status": "Online", "msg": "API de Missões do Discord"}

@app.get("/missoes")
def listar():
    return db.pegar_todas()

@app.post("/adicionar")
def adicionar(missao: dict):
    sucesso = db.salvar_missao(missao)
    if sucesso:
        return {"msg": "Missão salva com sucesso!"}
    else:
        raise HTTPException(status_code=400, detail="Essa missão já existe no banco.")