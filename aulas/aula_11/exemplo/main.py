'''
FastAPI: atualizando e excluindo dados com PUT e DELETE
Aula prática
CRUD
FastAPI

'''

'''
Agora vamos aprender a atualizar e excluir informações.
Imagine que uma loja possui um produto chamado Notebook. O preço mudou de R$ 3.500 para R$ 3.200. Como podemos atualizar esse produto pela API?
'''
# Conhecendo o CRUD
'''
CREATE
POST — cadastrar informações.
READ
GET — consultar informações.
UPDATE
PUT — atualizar informações.
DELETE
DELETE — excluir informações.

'''

from fastapi import FastAPI as fast
from pydantic import BaseModel

class Produto(BaseModel):
    nome:str
    preco:float
    estoque: int

produtos = [{
    "id": 1,
    "nome": "Notebook",
    "preco": 3500,
    "estoque": 10
}, {
    "id": 2,
    "nome": "Mouse",
    "preco": 50,
    "estoque": 50
}, {
    "id": 3,
    "nome": "Teclado",
    "preco": 150,
    "estoque": 30
}, {
    "id": 4,
    "nome": "Monitor",
    "preco": 1200,
    "estoque": 20
}, {
    "id": 5,
    "nome": "Impressora",
    "preco": 800,
    "estoque": 15
}]

app = fast()

# Atualizando informações com PUT

'''Imagine que precisamos alterar o preço do Notebook.
Atualmente:
{
    "id": 1,
    "nome": "Notebook",
    "preco": 3500,
    "estoque": 10
}
Queremos:
{
    "nome": "Notebook",
    "preco": 3200,
    "estoque": 8
}
'''

#Para isso, utilizamos o método PUT.
@app.put("/produtos/{produtos_id}")
def atualizar_produtos(produtos_id: int, produto_atualizado:Produto):
    for prod in produtos:
        if prod["id"] == produtos_id:
            prod["nome"] = produto_atualizado.nome
            prod["preco"] = produto_atualizado.preco
            prod["estoque"] = produto_atualizado.estoque
            return {"mensagem": "Produto atualizado com sucesso!",
                    "produto": produto_atualizado}
        
    return {"mensagem": "Produto não encontrado"}

'''
Entendendo o código
Vamos destacar três partes:
1. Recebendo o ID
produto_id: int
Identifica qual produto queremos atualizar.

2. Recebendo os novos dados
produto_atualizado: Produto
Recebe os dados enviados no corpo da requisição.

3. Atualizando o dicionário
produto["preco"] = produto_atualizado.preco
Substitui o preço antigo pelo novo.

'''

'''Excluindo informações com DELETE
Agora imagine que a loja não vende mais o Mouse.
Precisamos removê-lo da lista.
Para isso, utilizamos o método DELETE.
'''

#Excluindo informações com DELETE
@app.delete("/produtos/{produtos_id}")
def deletar_produtos(produtos_id:int):

    for prd in produtos:
        if prd["nome"] == produtos_id:

            produtos.remove(prd)
            return {"mensagem": "Produto removido com sucesso!"}
        
    return {"mensagem": "Produto não encontrado"}

'''
Entendendo o código
Vamos destacar três partes:
1. Recebendo o ID
produto_id: int
Identifica qual produto queremos excluir.

2. Recebendo os dados a serem excluídos
delet_produts: Produto
Recebe os dados enviados no corpo da requisição.

3. Excluindo o dicionário
produtos.remove(prd)
Remove o produto da lista.
'''