'''
Exercícios práticos
Agora é sua vez! Não vou entregar as soluções.
Exercício 1 — Primeira rota
Crie uma rota:
/sobre
Ela deverá retornar:
Nome do sistema.
Versão da API.
Linguagem utilizada.
'''

from fastapi import FastAPI as fast

app = fast() #Criei uma instância da classe FastAPI

@app.get("/") #Criei uma rota do tipo GET, que será acessada através do endereço /
def inicio(): #Criei uma função chamada inicio, que será executada quando a rota /for acessada
    return {"mensagem": "Minha primeira API!"} #Retorna uma mensagem em formato JSON


@app.get("/sobre") # Criei uma rota do tipo GET, que será acessada através do endereço /sobre
def perfil(): #Criei uma função chamada perfil, que será executada quando a rota /sobre for acessada
    return {
        "nome": "Minha primeira API",
        "versao": "1.0.0",
        "linguagem": "Python"
    }
