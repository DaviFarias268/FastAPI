from fastapi import APIRouter, Depends
from schemas.validadores import Produto, Cliente
from services.servic import cadastrar_cliente, cadastrar_produto, produtos, clientes
from schemas.validadores import validar_token

router = APIRouter() # Definindo o router assim eu consigo criar um grupo de rotas, e depois incluir esse grupo no main.py, para que fique mais organizado.

@router.get("/produtos", status_code=200)
def listar_produtos(token: str = Depends(validar_token)):
    return {"mensagem": "Listando produtos!", "produtos": produtos}

@router.post("/produtos", status_code=201)
def cadastrar_produto_endpoint(produto: Produto):
    produto_cadastrado = cadastrar_produto(produto)
    return {"mensagem": "Produto cadastrado com sucesso!", "produto": produto_cadastrado}


@router.get("/clientes", status_code=200)
def listar_clientes(token: str = Depends(validar_token)):
    return {"mensagem": "Listando clientes!", "clientes": clientes}

@router.post("/clientes", status_code=201)
def cadastrar_cliente_endpoint(cliente: Cliente):
    cliente_cadastrado = cadastrar_cliente(cliente)
    return {"mensagem": "Cliente cadastrado com sucesso!", "cliente": cliente_cadastrado}
