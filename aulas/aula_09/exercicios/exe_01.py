'''
Exercício 1 — Modelo de cliente
Crie uma classe Cliente utilizando BaseModel.
Ela deverá possuir:
nome: texto.
email: texto.
idade: inteiro.
'''
from pydantic import BaseModel
from fastapi import FastAPI as fast


class Cliente(BaseModel):
    nome: str
    email: str
    idade: int


app = fast()


@app.get("/") 
def inicio():
    return {"Mensagem":"Bem vindo ao inicio da minha FastAPI"}


'''
Exercício 2 — Cadastro de clientes
Crie uma rota:
POST /clientes
Ela deverá:
==========================================>
Receber um cliente.

Criar um dicionário com os dados recebidos.

Adicionar o cliente a uma lista.

Retornar uma mensagem de confirmação.

'''
cliente = []


@app.post("/clientes")
def cadastrar_cliente(novo_cliente: Cliente):
    cliente_cadastrado = {
        "id": len(cliente) + 1,
        "nome": novo_cliente.nome,
        "email": novo_cliente.email,
        "idade": novo_cliente.idade
    }

    cliente.append(cliente_cadastrado)

    return {
        "mensagem": "Cliente cadastrado!",
        "cliente": cliente_cadastrado
    }

'''
Exercício 3 — Consulta de clientes
Crie uma rota:
GET /clientes
Ela deverá retornar todos os clientes cadastrados.
'''

@app.get("/clientes")
def listar_clientes():
    return cliente

'''
Exercício 4 — Validação
Experimente enviar dados incorretos pelo Swagger.
Por exemplo:
Idade como texto.
Nome como número.
Campo obrigatório ausente.
Observe o que acontece com a resposta da API.

'''