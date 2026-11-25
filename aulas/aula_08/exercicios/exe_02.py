'''Exercício 2 — Lista de clientes
Crie uma lista Python com pelo menos três clientes.
Cada cliente deverá possuir:
id
nome
email
Depois, crie uma rota:
/clientes
Ela deverá retornar todos os clientes cadastrados.
'''


from fastapi import FastAPI as fast


app = fast()

cliente = [{
    "id": 1,
    "nome": "João",
    "email": "joao@example.com"
}]

@app.get("/") #Criei uma rota do tipo GET, que será acessada através do endereço /

def inicio(): #Criei uma função chamada inicio, que será executada quando a rota /for acessada
    return {"mensagem": "Minha primeira API!"} #Retorna uma mensagem em formato JSON


@app.get("/clientes") #Criei uma rota do tipo GET, que será acessada através do endereço /clientes
def clientes_():
    return cliente
