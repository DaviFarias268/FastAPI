'''
Exercício 1 — Buscar cliente pelo ID

Crie uma lista com três clientes.

Cada cliente deverá possuir:

id
nome
email

Crie a rota:

GET /clientes/{cliente_id}

Ela deverá localizar e retornar o cliente correspondente.
'''

from fastapi import FastAPI as fast

clientes = [{
    "id": 1,
    "nome": "João",
    "email": "joao@example.com"
}, {
    "id": 2,
    "nome": "Maria",
    "email": "maria@example.com"
}, {
    "id": 3,
    "nome": "Pedro",
    "email": "pedro@example.com"
}]

app = fast()

@app.get("/clientes/{cliente_id}")

def perfil_clientes(cliente_id:int):

    for client in clientes:
        if client["id"] == cliente_id:
            return {"Mensagem":"Cliente encontrado", "cliente": client}

    return {"Mensagem":"Cliente nao encontrado"}

'''
Exercício 2 — Buscar funcionário pelo nome
Crie uma lista de funcionários.
Cada funcionário deverá possuir:
id
nome
cargo
Crie uma rota que permita pesquisar funcionários pelo nome utilizando Query Parameters.
Exemplo:
GET /funcionarios?nome=Carlos
'''

funcionarios = [{
    "id": 1,
    "nome": "Carlos",
    "cargo": "Gerente"
}, {
    "id": 2,
    "nome": "Ana",
    "cargo": "Analista"
}, {
    "id": 3,
    "nome": "Pedro",
    "cargo": "Desenvolvedor"
}]

@app.get("/funcionarios")
def filtrar_funcionarios(nome:str):

    resultado = []

    for fc in funcionarios:
        if nome.lower() in fc["nome"].lower():
            resultado.append(fc)
            return {"Mensagem":"Funcionario encontrado", "funcionario": resultado}

    return {"Mensagem":"Funcionario nao encontrado"}

'''Exercício 3 — Filtro opcional
Crie uma rota de produtos que:
Retorne todos os produtos quando não houver filtro.
Retorne apenas os produtos que correspondam ao nome informado quando houver filtro.'''

produtos = [{
    "id": 1,
    "nome": "Notebook",
    "preco": 2500.0,
    "estoque": 10
}, {
    "id": 2,
    "nome": "Mouse",
    "preco": 50.0,
    "estoque": 50
}, {
    "id": 3,
    "nome": "Teclado",
    "preco": 100.0,
    "estoque": 30
}]

@app.get("/produtos")
def filtrar_produtos(nome: str):

    if not nome:
        return produtos

    resultado = []

    for produto in produtos:
        if nome.lower() in produto["nome"].lower():
            resultado.append(produto)

    return resultado