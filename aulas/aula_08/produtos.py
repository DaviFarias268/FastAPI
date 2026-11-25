
#Criando uma rota de produtos

from fastapi import FastAPI

app = FastAPI()


produtos = [
    {"id": 1, "nome": "Notebook", "preco": 3500},
    {"id": 2, "nome": "Mouse", "preco": 80},
    {"id": 3, "nome": "Teclado", "preco": 150}
]

@app.get("/") #Pagina inicial da API

def inicio():
    return {"mensagem": "API de vendas funcionando!"}

@app.get("/produtos")
def listar_produtos(): #Criei uma rota do tipo GET, que será acessada através do endereço /produtos
    return produtos
