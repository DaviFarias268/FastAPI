# códigos HTTP, respostas e tratamento de erros
'''
Objetivos da aula
Ao terminar, você deverá conseguir:
Entender os principais códigos HTTP.
Utilizar HTTPException.
Definir códigos de resposta com status_code.
Tratar erros de forma profissional.
Melhorar as respostas do seu CRUD.
'''

from fastapi import FastAPI as fast , HTTPException as http
from pydantic import BaseModel

app = fast()

@app.get("/",status_code=200) #Primeira rota do tipo GET, que é utilizada para solicitar informações da API.
def inicio():
    return {"mensagem": "Minha primeira API!"}

#Criando a classe Produto utilizando Pydantic
class Produto(BaseModel):
    nome: str
    preco: float
    estoque: int

#Crindo um modelo de dados e uma lista para armazenar os produtos.
produtos = [
    {
        "id": 1,
        "nome": "Notebook",
        "preco": 3500.0,
        "estoque": 10
    },
    {
        "id": 2,
        "nome": "Mouse",
        "preco": 50.0,
        "estoque": 50
    }
]

@app.get("/produtos/{produto_id}",status_code=200) # Definindo a rota GET para buscar um produto pelo ID.
def mostrar_produtos(produto_id: int):
    for produto in produtos:
        if produto["id"] == produto_id:
            return produto
    raise http(status_code=404, detail="Produto não encontrado.") # Levantando uma exceção HTTP com código 404 e mensagem de erro.


#. Utilizando status_code nas rotas
@app.post("/produtos",status_code = 201) # Definindo a rota POST para adicionar um novo produto.
def adicionar_produto(produto: Produto):
    novo_produto = {
        "id": len(produtos) + 1,
        "nome": produto.nome,
        "preco": produto.preco,
        "estoque": produto.estoque
    }
    produtos.append(novo_produto)
    return {"mensagem": "Produto adicionado com sucesso.", "produto": novo_produto}


@app.delete("/produtos/{produto_id}",status_code=200) # Definindo a rota DELETE para excluir um produto pelo ID.
def excluir_produto(produto_id: int):
    for produto in produtos:
        if produto["id"] == produto_id:
            produtos.remove(produto)
            return {"mensagem": "Produto excluído com sucesso."}
    raise http(status_code=404, detail="Produto não encontrado.") # Levantando uma exceção HTTP com código 404 e mensagem de erro.