'''
Desafio — API de gerenciamento de produtos
Desafio da aula
Agora vamos reunir tudo que aprendemos até aqui.
Sua missão é construir uma API de gerenciamento de produtos.

Requisitos:
Criar uma lista inicial com cinco produtos.
Criar um modelo Produto utilizando Pydantic.
Implementar GET para listar produtos.
Implementar GET para buscar produto por ID.
Implementar POST para cadastrar produto.
Implementar PUT para atualizar produto.
Implementar DELETE para excluir produto.
Retornar mensagens quando o produto não existir.

Regras adicionais:
Cada produto deve possuir um ID.
O ID deve ser gerado automaticamente no cadastro.
Não permita que uma atualização altere o ID do produto.
Teste todas as operações no Swagger.
Não utilize banco de dados ainda.

'''
from fastapi import FastAPI as fast
from pydantic import BaseModel

# Definindo o modelo Produto utilizando Pydantic para validar os dados recebidos na API.
class Produto(BaseModel):
    nome: str
    descricao: str
    preco: float
app = fast()

# Lista inicial de produtos com cinco produtos
produtos = []

@app.get("/")
def inicio():
    return {"mensagem": "Bem-vindo à API de gerenciamento de produtos!"}

@app.get("/produtos/{produto_id}")
def buscar_produto(produto_id: int):
    resultado = []

    for produto in produtos:
        if produto["id"] == produto_id:
            resultado.append(produto)
            break

    if not resultado:
        return {"mensagem": "Produto não encontrado."}

    return resultado[0]

# implementar post para cadastrar produto
@app.post("/produtos")
def cadastrar_produto(produto: Produto):
    cadastro_produto = {
        "id": len(produtos) + 1,
        "nome": produto.nome,
        "descricao": produto.descricao,
        "preco": produto.preco
    }
    produtos.append(cadastro_produto)
    return {"mensagem": "Produto cadastrado com sucesso.", "produto": cadastro_produto}

# implementar put para atualizar produto
@app.put("/produtos/{produto_id}")
def atualizar_produto(produto_id: int, produto: Produto):
    for p in produtos:
        if p["id"] == produto_id:
            p["nome"] = produto.nome
            p["descricao"] = produto.descricao
            p["preco"] = produto.preco
            return {"mensagem": "Produto atualizado com sucesso.", "produto": p}

    return {"mensagem": "Produto não encontrado."}

# implementar delete para excluir produto
@app.delete("/produtos/{produto_id}") # Definindo a rota DELETE para excluir um produto pelo ID.
def excluir_produto(produto_id: int):
    for p in produtos:
        if p["id"] == produto_id:
            produtos.remove(p)
            return {"mensagem": "Produto excluído com sucesso."}

    return {"mensagem": "Produto não encontrado."}