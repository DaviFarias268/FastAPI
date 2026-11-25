'''Exercício 3 — Lista de funcionários
Crie uma lista com funcionários contendo:
ID.
Nome.
Cargo.
Salário.
Crie uma rota:
/funcionarios
'''

from fastapi import FastAPI as fast

app = fast()

funcionarios = [
    {"id": 1, "nome": "Carlos", "cargo": "Gerente", "salario": 5000},
    {"id": 2, "nome": "Ana", "cargo": "Analista", "salario": 4000},
    {"id": 3, "nome": "Pedro", "cargo": "Desenvolvedor", "salario": 4500}
]

@app.get("/") #Criei uma rota do tipo GET, que será acessada através do endereço /
def inicio(): #Criei uma função chamada inicio, que será executada quando a rota /for acessada
    return {"mensagem": "Minha primeira API!"} #Retorna uma mensagem em formato JSON

@app.get("/funcionarios") #Criei uma rota do tipo GET, que será acessada através do endereço /funcionarios
def listar_funcionarios(): #Criei uma função chamada listar_funcionarios, que será executada quando a rota /funcionarios for acessada
    return funcionarios #Retorna a lista de funcionários em formato JSON