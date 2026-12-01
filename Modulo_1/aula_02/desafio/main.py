'''
Desafio da aula — API de cadastro de produtos
Desafio prático
Agora vamos construir uma parte de um sistema comercial.
Sua missão é desenvolver uma API que permita cadastrar e consultar produtos.
Requisitos:

Criar o modelo Produto com BaseModel.

Criar uma lista para armazenar os produtos.

Criar uma rota POST /produtos.

Criar uma rota GET /produtos.

Cada produto deve possuir um ID automático.

A API deve retornar os dados cadastrados.

Testar o cadastro de pelo menos três produtos.

Regras:
Não utilize banco de dados ainda.
Não utilize bibliotecas além das necessárias para FastAPI.
Organize seu código.
Utilize funções para separar as responsabilidades.
'''

from fastapi import FastAPI as fast

from pydantic import BaseModel

class Produto(BaseModel):
    id: int = None
    nome: str
    preco: float
    descricao: str

produtos = [] #Criar uma lista para armazenar os produtos.

app = fast()

@app.post("/produtos")
def criar_produtos(produtos_novos:Produto):
    
    produtos_cadastrados = {
        "id": len(produtos) + 1,
        "nome": produtos_novos.nome,
        "preco": produtos_novos.preco,
        "descricao": produtos_novos.descricao
    }

    produtos.append(produtos_cadastrados)

    return {    
        "mensagem": "Produto cadastrado!",
        "produto": produtos_cadastrados
    }

#Cada api deve retornar os dados cadastrados.
@app.get("/produtos") #Criar uma rota GET /produtos. e retornar todos os produtos cadastrados.
def consultar_produtos():
    return {"produtos": produtos}
