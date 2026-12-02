'''
 Desafio da aula — Protegendo uma API de loja
Desafio prático
Nível intermediário
Imagine que você está desenvolvendo uma API para uma loja virtual.

Sua missão é criar uma dependência que proteja as rotas de clientes e produtos.
Requisitos:

Criar uma função verificar_acesso.
Receber uma chave de acesso.
Validar se a chave é "loja2026".
Retornar erro 401 se a chave estiver incorreta.
Criar as rotas /clientes e /produtos.
Utilizar a mesma dependência nas duas rotas.
Não precisa utilizar banco de dados. Vamos trabalhar somente com FastAPI e Python.

'''

from fastapi import FastAPI as fast
from routes import rotas_api


app = fast()

app.include_router(rotas_api.router, prefix="/api", tags=["API Loja"]) #Cria um router para a rota /api

@app.get("/",tags=["Início"], status_code=200)
def root():
    return {"mensagem": "Bem-vindo à API Loja!"}

