import os
import sys
from playwright.sync_api import sync_playwright
from database import Quest_DB

def obter_configuracao():
    """Lê os argumentos da linha de comando para definir o navegador."""
    user_name = os.getlogin()
    
    # Padrão é Chrome se nada for passado
    navegador = "chrome"
    if "--opera" in sys.argv:
        navegador = "opera"
    
    if navegador == "chrome":
        return {
            "path": f"C:\\Users\\{user_name}\\AppData\\Local\\Google\\Chrome\\User Data",
            "exec": None,
            "nome": "Google Chrome"
        }
    else:
        return {
            "path": f"C:\\Users\\{user_name}\\AppData\\Roaming\\Opera Software\\Opera GX Stable",
            "exec": f"C:\\Users\\{user_name}\\AppData\\Local\\Programs\\Opera GX\\opera.exe",
            "nome": "Opera GX"
        }

def rodar_scraper():
    config = obter_configuracao()
    db = Quest_DB()
    
    print(f"🚀 Iniciando automação usando o perfil do {config['nome']}...")

    with sync_playwright() as p:

        launch_args = {
            "user_data_dir": config["path"],
            "headless": False,
            "args": ["--no-sandbox"]
        }
        
        if config["exec"]:
            launch_args["executable_path"] = config["exec"]

        context = p.chromium.launch_persistent_context(**launch_args)
        page = context.new_page()
        
        page.goto("https://discord.com/quest-home", wait_until="networkidle")
        
        print("🔍 Aguardando carregamento das missões...")
        page.wait_for_timeout(10000)

        print("🔍 Buscando cards de missões...")
        
        
        cards = page.get_by_text("MISSÃO:").all()
        
        if not cards:

            cards = page.query_selector_all("div[class*='title'], h3, strong")

        novas = 0
        for card in cards:
            texto_completo = card.inner_text().strip()
            

            if texto_completo and len(texto_completo) > 5:

                titulo_limpo = texto_completo.replace("\n", " ")
                
                nova_quest = {
                    "titulo": titulo_limpo,
                    "plataforma": "PC / Aplicativo",
                    "status": "Disponível",
                    "capturado_via": config['nome']
                }
                
                if db.salvar_missao(nova_quest):
                    print(f"✅ Nova missão detectada: {titulo_limpo}")
                    novas += 1
                else:

                    print(f"ℹ️ Já cadastrada: {titulo_limpo[:30]}...")

        if novas == 0:
            print("⚠️ Nenhuma missão nova foi extraída. Verifique se a página carregou os cards.")
        print("\n✨ Processo de captura concluído!")
        print("📌 O navegador ficará aberto para você conferir. Feche manualmente o terminal para encerrar.")

        # --- ROLAGEM AUTOMÁTICA ---
        print("🖱️ Rolando a página para carregar todas as missões...")
        for _ in range(3):
            page.mouse.wheel(0, 1000)
            page.wait_for_timeout(1000)

        print("🔍 Analisando cards de missões...")
        
        cards = page.query_selector_all("div[class*='container']") 

        novas = 0
        for card in cards:
            try:
                titulo_el = card.query_selector("h3")
                if not titulo_el: continue
                titulo = titulo_el.inner_text().strip()

                texto_card = card.inner_text()
                
                if "terminou" in texto_card.lower() or "expirou" in texto_card.lower():
                    status = "Expirada"
                elif "Aceitar missão" in texto_card:
                    status = "Disponível"
                else:
                    status = "Encerrada"

                missao_formatada = {
                    "titulo": titulo,
                    "plataforma": "PC / App",
                    "status": status,
                    "data_registro": datetime.now(),
                    "capturado_via": config['nome']
                }

                if db.salvar_missao(missao_formatada):
                    print(f"✅ [{status}] {titulo}")
                    novas += 1
                else:

                    db.collection.update_one(
                        {"titulo": titulo},
                        {"$set": {"status": status}}
                    )

            except Exception as e:
                continue

        print(f"\n✨ Varredura completa. {novas} novas missões adicionadas.")
        
        input("Pressione Enter no terminal para fechar o script e o navegador...")

if __name__ == "__main__":
    rodar_scraper()