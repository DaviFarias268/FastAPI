'''Desafio da aula — API de uma loja
Desafio

Sem solução antecipada

Agora vamos construir algo parecido com um projeto real de Backend.

Sua missão é criar uma API chamada API Loja.

Ela deverá possuir:

Uma rota inicial /.

Uma rota /produtos que retorna todos os produtos.

Uma rota /clientes que retorna todos os clientes.

Uma rota /funcionarios que retorna todos os funcionários.

Requisitos:

Utilize FastAPI.

Organize os dados em listas de dicionários.

Cada registro deve possuir um ID.

Retorne os dados utilizando return.

Teste todas as rotas em /docs.

Não precisa utilizar banco de dados nesta aula.
'''

from fastapi import FastAPI

app = FastAPI()

produtos = [{
    "id": 1,
    "nome": "Notebook",
    "preco": 3500.00
},
    {
    "id": 2,
    "nome": "Smartphone",
    "preco": 2500.00
},
    {
    "id": 3,
    "nome": "Tablet",
    "preco": 1500.00
}]

clientes = [{
    "id": 1,
    "nome": "João Silva",
    "email": "joao.silva@email.com",
    "telefone": "123456789"
},
    {
    "id": 2,
    "nome": "Maria Oliveira",
    "email": "maria.oliveira@email.com",
    "telefone": "987654321"
}]

funcionarios = [{
    "id": 1,
    "nome": "Carlos Santos",
    "cargo": "Vendedor",
    "salario": 2500.00
},
    {
    "id": 2,
    "nome": "Ana Costa",
    "cargo": "Gerente",
    "salario": 3500.00
}]

try:
    @app.get("/") # Criei uma rota do tipo GET, que será acessada através do endereço /
    def inicio(): # Criei uma função chamada inicio, que será executada quando a rota / for acessada
        return {"mensagem": "Bem-vindo à API Loja!"} # Retorna uma mensagem em formato JSON



    @app.get("/produtos") # Criei uma rota do tipo GET, que será acessada através do endereço /produtos
    def listar_produtos(): # Criei uma função chamada listar_produtos, que será executada quando a rota /produtos for acessada
        return produtos # Retorna a lista de produtos em formato JSON


    @app.get("/clientes") # Criei uma rota do tipo GET, que será acessada através do endereço /clientes
    def listar_clientes(): # Criei uma função chamada listar_clientes, que será executada quando a rota /clientes for acessada
        return clientes # Retorna a lista de clientes em formato JSON


    @app.get("/funcionarios") # Criei uma rota do tipo GET, que será acessada através do endereço /funcionarios
    def listar_funcionarios(): # Criei uma função chamada listar_funcionarios, que será executada quando a rota /funcionarios for acessada
        return funcionarios # Retorna a lista de funcionários em formato JSON

except Exception as e:
    print(f"Ocorreu um erro: {e}") # Imprime a mensagem de erro caso ocorra algum problema na execução do código