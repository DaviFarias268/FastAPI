'''Desafio — API de consulta de produtos
Desafio prático
Vamos melhorar nossa API Loja.
Sua missão é criar uma API que permita consultar produtos de diferentes maneiras.
Requisitos:
Criar uma lista com pelo menos cinco produtos.
Criar uma rota GET /produtos para listar todos.
Criar uma rota GET /produtos/{produto_id} para buscar pelo ID.
Criar uma rota GET /produtos/busca para pesquisar pelo nome.
Retornar uma mensagem quando não encontrar o produto.
Testar todas as rotas no Swagger.
'''

from fastapi import FastAPI as fast

app = fast()

produtos = [
    {"id": 1, "nome": "Notebook", "preco": 3500.0, "estoque": 10},
    {"id": 2, "nome": "Mouse", "preco": 80.0, "estoque": 50},
    {"id": 3, "nome": "Teclado", "preco": 150.0, "estoque": 30},
    {"id": 4, "nome": "Monitor", "preco": 1200.0, "estoque": 20},
    {"id": 5, "nome": "Impressora", "preco": 800.0, "estoque": 15}
]

@app.get("/produtos") #Definindo a rota GET para listar todos os produtos cadastrados.
def listar_produtos():
    return produtos

#A ordem das rotas é importante, pois o FastAPI avalia as rotas na ordem em que são definidas. Se a rota /produtos/busca for definida antes da rota /produtos/{produto_id}, a rota de busca será avaliada primeiro, e a rota de busca não funcionará corretamente. Portanto, é importante definir a rota /produtos/busca antes da rota /produtos/{produto_id} para garantir que ambas funcionem corretamente.

@app.get("/produtos/busca") #Definindo a rota GET para pesquisar produtos pelo nome.
def filtrar_produtos(nome: str):

    resultado = []

    for produto in produtos:
        if nome.lower() in produto["nome"].lower():
            resultado.append(produto)  
             
    return resultado


@app.get("/produtos/{produto_id}") #Definindo a rota GET para buscar um produto pelo ID.
def buscar_produto(produto_id: int):
    for produto in produtos:
        if produto["id"] == produto_id:
            return produto
    return {"Mensagem": "Produto não encontrado"}

