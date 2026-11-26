from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Produto(BaseModel):
    nome: str
    preco: float
    estoque: int

produtos = [] # Criando uma lista vazia para armazenar os produtos cadastrados.

@app.post("/produtos") # Definindo a rota POST para cadastrar um novo produto.

def cadastrar_produto(produto: Produto): # O parâmetro "produto" é do tipo Produto, que é o modelo de dados definido anteriormente. Isso significa que a função espera receber um objeto JSON com os campos "nome", "preco" e "estoque".
    novo_produto = {
        "id": len(produtos) + 1,
        "nome": produto.nome,
        "preco": produto.preco,
        "estoque": produto.estoque
    }

    produtos.append(novo_produto)

    return {
        "mensagem": "Produto cadastrado!",
        "produto": novo_produto
    }

@app.get("/produtos") # Definindo a rota GET para listar todos os produtos cadastrados.
def listar_produtos():
    return produtos

