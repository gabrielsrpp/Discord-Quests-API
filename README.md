# 🎮 Discord Orb Missions Tracker API

Este projeto é um ecossistema completo para monitorar, capturar e exibir as missões (Quests) do Discord que dão Orbs. Ele utiliza automação de navegador para contornar áreas logadas, armazena os dados em nuvem (NoSQL) e os expõe através de uma API moderna.

## 🚀 Funcionalidades
- **Scraper:** Automação com Playwright que utiliza cookies do navegador (Chrome ou Opera GX) para acessar a área logadas de Quests.
- **Detecção Inteligente:** Identifica se a missão está "Disponível" ou "Expirada" analisando os cards em tempo real.
- **Database Cloud:** Persistência no MongoDB Atlas com lógica de não duplicidade.
- **API REST:** Interface FastAPI com documentação Swagger automática.

---

## 📸 Demonstração do Projeto

### 1. Painel de Missões no Discord
O robô acessa esta interface para extrair os dados:

#
<img width="1219" height="867" alt="image" src="https://github.com/user-attachments/assets/62f0174a-2304-4830-bd78-888b5d2ee036" />


### 2. API em Funcionamento
Retorno JSON com os dados capturados e armazenados no MongoDB:

#
<img width="1537" height="832" alt="image" src="https://github.com/user-attachments/assets/beed4728-6aa6-48d8-8a8b-39e49dc1c9f9" />

#

<img width="1542" height="828" alt="image" src="https://github.com/user-attachments/assets/e1ddcc38-a37a-49fe-9031-0ea54e8159bf" />


#

<img width="436" height="364" alt="image" src="https://github.com/user-attachments/assets/bec011bd-e875-4c91-887e-eab90b0c73b9" />


---

## 🛠️ Tecnologias Utilizadas
- **Linguagem:** Python 3.x
- **Framework API:** FastAPI
- **Automação:** Playwright (Chromium)
- **Banco de Dados:** MongoDB Atlas (NoSQL)
- **Servidor:** Uvicorn

---

## ⚙️ Como Funciona (Importante!)

### ⚠️ Requisito de Login
Este projeto **não funciona com o executável (.exe) do Discord**. Por questões de segurança e facilidade de acesso a dados, a automação utiliza o **Contexto Persistente** do seu navegador web.

**Para funcionar corretamente:**
1. Você deve estar logado na sua conta do Discord através do seu navegador (Chrome ou Opera GX).
2. O navegador deve estar fechado no momento em que você rodar o script, para que o Playwright possa assumir o controle do seu perfil de usuário e cookies.

### Passos para Rodar:

1. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   
   playwright install chromium
   
   adicione seu MONGO_URI no arquivo .env

   uvicorn main:app --port 8000

   python scraper.py  (Chrome padão)

   python scraper.py --opera
