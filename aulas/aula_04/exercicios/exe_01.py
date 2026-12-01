'''
Exercício 1 — Atualizar clientes
Crie uma rota:
PUT /clientes/{cliente_id}
Ela deverá permitir atualizar:
Nome.
Email.
Idade.
Regras:
Localizar o cliente pelo ID.
Atualizar seus dados.
Informar se o cliente não existir.

'''

from fastapi import FastAPI as fast
from pydantic import BaseModel

#Criando nosso primeiro modelo de dados com Pydantic, que será utilizado para receber os dados do cliente.
class Cliente(BaseModel):
    nome:str
    email:str
    idade:int

app = fast()

clientes = [{
    "id": 1,
    "nome": "João",
    "email": "joao@email.com",
    "idade": 30
}, {
    "id": 2,
    "nome": "Maria",
    "email": "maria@email.com",
    "idade": 25
}, {
    "id": 3,
    "nome": "Pedro",
    "email": "pedro@email.com",
    "idade": 40
}]

# Criei uma rota do tipo GET, que seria acessada através do endereço /
@app.get("/")
def inicio():
    return {"Mensagem":"Bem vindo ao inicio da minha FastAPI"}

# Criei uma rota do tipo PUT, que seria acessada através do endereço /clientes/{cliente_id}
@app.put("/clientes/{cliente_id}")
def atualizar_clientes(cliente_id:int, cliente_atualizado:Cliente):
    for cliente in clientes:
        if cliente["id"] == cliente_id:

            cliente["nome"] = cliente_atualizado.nome
            cliente["email"] = cliente_atualizado.email
            cliente["idade"] = cliente_atualizado.idade
            return {"mensagem": "Cliente atualizado com sucesso!"}
        
    return {"mensagem": "Cliente não encontrado."}

@app.get("/clientes")
def listar_clientes():
    return clientes