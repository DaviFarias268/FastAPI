'''
Exercício 2 — Cadastro de produto
Crie uma rota POST para cadastrar produtos.
Regras:
Utilize Pydantic.
Adicione o produto à lista.
Retorne o código HTTP 201.
Retorne uma mensagem de confirmação.

'''

from fastapi import FastAPI as fast, HTTPException as http
from pydantic import BaseModel

class Produto(BaseModel):
    nome: str
    descricao: str
    preco: float

produtos = [
    {"id": 1, "nome": "Notebook", "descricao": "Notebook Gamer", "preco": 3500.0},
    {"id": 2, "nome": "Mouse", "descricao": "Mouse Gamer", "preco": 50.0},
    {"id": 3, "nome": "Teclado", "descricao": "Teclado Gamer", "preco": 150.0},
    {"id": 4, "nome": "Monitor", "descricao": "Monitor Gamer", "preco": 1000.0},]

app = fast()

@app.get("/")
def inicio():
    return {"mensagem": "Bem-vindo à API de gerenciamento de produtos!"}

#definindo a rota POST para cadastrar um novo produto.
@app.post("/produtos",status_code = 201) # Definindo a rota POST para adicionar um novo produto.
def cadastrar_produto(produto: Produto):

    if not produto.nome or not produto.descricao or not produto.preco:
        raise http(status_code=400, detail="Todos os campos são obrigatórios.")

    novo_produto = {
        "id": len(produtos) + 1,
        "nome": produto.nome,
        "descricao": produto.descricao,
        "preco": produto.preco
    }
    produtos.append(novo_produto)
    return {"mensagem": "Produto cadastrado com sucesso.", "produto": novo_produto}

@app.get("/produtos",status_code=200) # Definindo a rota GET para listar todos os produtos.
def listar_produtos():
    return {"produtos": produtos}