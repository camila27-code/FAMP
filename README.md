🚀 Projeto FastAPI - Guia de Início Rápido

Este documento contém as instruções fundamentais para configurar e rodar sua API com Python.

🛠️ Configuração do Ambiente

Siga a ordem dos comandos no seu terminal (dentro da pasta do projeto):

1️⃣ Criar e Ativar Ambiente Virtual (Virtualenv)

O ambiente virtual isola as bibliotecas deste projeto das do seu sistema.

🪟 No Windows (PowerShell):
python -m venv venv
.\venv\Scripts\activate
🍎🐧 No Mac ou Linux:
python3 -m venv venv
source venv/bin/activate
2️⃣ Instalação do FastAPI e Servidor
pip install fastapi uvicorn
💻 Estrutura de Código Inicial (main.py)

Crie um arquivo chamado main.py e adicione este código básico:

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Online", "msg": "Bem-vindo ao FastAPI"}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id, "mensagem": "Busca realizada"}
🚀 Como Executar o Projeto

Com o terminal aberto na pasta e o ambiente (venv) ativo, rode:

uvicorn main:app --reload
🌐 Acessar no Navegador

Após iniciar o servidor, acesse:

API: http://127.0.0.1:8000

Documentação Swagger (Interativa): http://127.0.0.1:8000/docs

Documentação ReDoc: http://127.0.0.1:8000/redoc

📋 Comandos Úteis
Ação	Comando
Salvar pacotes instalados	pip freeze > requirements.txt
Instalar pacotes de um projeto	pip install -r requirements.txt
Sair do ambiente virtual	deactivate
Quebra de linha no VS Code	Alt + Z
