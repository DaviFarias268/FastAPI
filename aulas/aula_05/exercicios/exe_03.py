'''
Exercício 3 — Exclusão
Crie uma rota DELETE.
Regras:
Procure o produto pelo ID.
Exclua quando encontrar.
Retorne 404 quando não existir.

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

#definindo a rota DELETE para excluir um produto pelo ID.

@app.delete("/produtos/{produto_id}",status_code=200) # Definindo a rota DELETE para excluir um produto pelo ID.
def excluir_produto(produto_id: int):
    for produto in produtos:
        if produto["id"] == produto_id:
            produtos.remove(produto)
            return {"mensagem": "Produto excluído com sucesso."}
        
    raise http(status_code=404, detail="Produto não encontrado.")