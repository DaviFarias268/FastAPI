''' Objetivos da aula
Ao terminar, você deverá conseguir:
Entender a diferença entre GET e POST.
Receber informações enviadas para uma API.
Conhecer o Pydantic.
Criar modelos de dados.
Cadastrar produtos utilizando FastAPI.
Testar requisições pelo Swagger.
'''
# Conhecendo o Pydantic
'''O FastAPI utiliza o Pydantic para validar e organizar os dados recebidos.
Imagine que sua API espera receber um produto assim:
{
    "nome": "Notebook",
    "preco": 3500.00,
    "estoque": 10
}
Mas alguém envia:
{
    "nome": "Notebook",
    "preco": "banana",
    "estoque": "dez"
}
'''

#Criando nosso primeiro modelo

from pydantic import BaseModel #Verifica se os dados recebidos estão corretos, de acordo com o modelo criado.
from fastapi import FastAPI


app = FastAPI()

class Produto(BaseModel): #Você pode criar quantos modelos quiser, para cada tipo de dado que sua API espera receber.
    nome: str
    preco: float
    estoque: int


@app.get("/") #Definido a rota GET, que é utilizada para solicitar informações da API.
def inicio():
    return {"mensagem": "Minha primeira API!"}

#Criando nossa primeira rota POST
@app.post("/produtos") #Definido a rota POST, que é utilizada para enviar informações para a API.
def cadastrar_produto(produto: Produto):
    return {"mensagem": "Produto cadastrado com sucesso!", "produto": produto}


@app.get("/produtos") #Definido a rota GET, que é utilizada para solicitar informações da API.
def listar_produtos():
    return {"mensagem": "Listando produtos cadastrados!"}