'''
Exercício 1 — Criando rotas de clientes
Crie:
routes/clientes.py

Adicione um APIRouter com:
GET / para listar clientes.
GET /{cliente_id} para buscar um cliente.

Depois, conecte esse Router ao main.py.
'''

from fastapi import APIRouter as rt, HTTPException
from Modulo_2.Exercicios_modulo_2.Exercicio_01.schemas.cliente import Cliente #Esse Cliente é a classe que criamos la no schema no arquivo schemas/cliente.py
from Modulo_2.Exercicios_modulo_2.Exercicio_01.Services.clientes_service import cadastrar_cliente, lista_clientes

router = rt()

@router.get("/", status_code=200)
def listar_clientes():
    return {"mensagem": "Listando clientes!", "clientes": lista_clientes}

@router.get("/{cliente_id}", status_code=200)
def buscar_cliente(cliente_id: int):
    for cliente in lista_clientes:
        if cliente["id"] == cliente_id:
            return {"mensagem": "Cliente encontrado!", "cliente": cliente}

    raise HTTPException(status_code=404, detail="Cliente não encontrado")

@router.post("/", status_code=201)
def cadastrar_cliente_route(cliente: Cliente):
    novo_cliente = cadastrar_cliente(cliente) #Aqui estamos usando a função que criamos la no arquivo services/clientes_service.py e a variavel novo_cliente vai receber o retorno da função cadastrar_cliente(cliente) que é o dicionário do cliente cadastrado.
    return {"mensagem": "Cliente cadastrado com sucesso!", "cliente": novo_cliente}

