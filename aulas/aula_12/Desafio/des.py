'''
 Desafio — API Loja com tratamento profissional
Desafio da aula
Vamos melhorar nossa API Loja.
Sua missão é construir um CRUD com respostas HTTP adequadas.
Requisitos:
Operação
Resultado esperado
GET produtos
200
GET produto inexistente
404
POST produto
201
PUT produto existente
200
PUT produto inexistente
404
DELETE produto existente
200
DELETE produto inexistente
404

Regras adicionais:
Utilize HTTPException.
Utilize status do FastAPI.
Utilize Pydantic para validar produtos.
Gere IDs automaticamente.
Teste todas as operações no Swagger.

'''

from fastapi import FastAPI as fast, HTTPException as http
from pydantic import BaseModel

class Produto(BaseModel):
    nome: str
    descricao: str
    preco: float

produtos = []

app = fast()

@app.get("/")
def inicio():
    return {"mensagem": "Bem-vindo à API de gerenciamento de produtos!"}

#Criando uma rota GET para buscar todos os produtos na lista de produtos. Se a lista estiver vazia, será retornado um erro 404 com uma mensagem informando que nenhum produto foi encontrado.

@app.get("/produtos", status_code=200)
def listar_produtos():
    if not produtos:
        raise http(status_code=404, detail="Nenhum produto encontrado.")
    
    return produtos

#Criando uma rota post para cadastrar um novo produto na lista de produtos. Se algum dos campos obrigatórios estiver vazio, será retornado um erro 400 com uma mensagem informando que todos os campos são obrigatórios.
@app.post("/produtos", status_code=201)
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
    return novo_produto

#Criando uma rota put para atualizar um produto existente na lista de produtos. Se o produto não for encontrado, será retornado um erro 404 com uma mensagem informando que o produto não foi encontrado. Se algum dos campos obrigatórios estiver vazio, será retornado um erro 400 com uma mensagem informando que todos os campos são obrigatórios.
@app.put("/produtos/{produto_id}", status_code=200)
def atualizar_produto(produto_id: int, produto: Produto):
    for p in produtos:
        if p["id"] == produto_id:
            p["nome"] = produto.nome
            p["descricao"] = produto.descricao
            p["preco"] = produto.preco
            return p

    raise http(status_code=404, detail="Produto não encontrado.")

#Criando uma rota delete para excluir um produto existente na lista de produtos. Se o produto não for encontrado, será retornado um erro 404 com uma mensagem informando que o produto não foi encontrado.
@app.delete("/produtos/{produto_id}", status_code=200)
def excluir_produto(produto_id: int):
    for p in produtos:
        if p["id"] == produto_id:
            produtos.remove(p)
            return {"mensagem": "Produto excluído com sucesso."}

    raise http(status_code=404, detail="Produto não encontrado.")