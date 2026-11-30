'''
Exercício 1 — Busca de produto
Crie uma rota GET que procure um produto pelo ID.
Regras:
Se encontrar, retorne o produto.
Se não encontrar, utilize HTTPException.
O erro deverá possuir status 404.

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


@app.get("/produtos/{produto_id}",status_code=200) # Definindo a rota GET para buscar um produto pelo ID.
def buscar_produto(produto_id: int):

    for produto in produtos:
        if produto["id"] == produto_id:
            return produto
        
    raise http(status_code=404, detail="Produto não encontrado.")