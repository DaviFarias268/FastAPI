#Criando um arquivo routes, onde meu endepoint de produtos vai ficar, para que o main.py fique mais organizado.

from fastapi import APIRouter
from Modulo_2.Exercicios_modulo_2.Desafio.schemas.validador_produto import Produto
from Modulo_2.Exercicios_modulo_2.Desafio.services.sv_produto import cadastrar_produto, lista_produtos

router = APIRouter()


#Cria um endpoint de produtos
@router.get("/", status_code=200)
def listar_produtos():
    return {"mensagem": "Listando produtos!", "produtos": lista_produtos}

#Cria um endpoint para buscar produtos por id
@router.get("/{produto_id}", status_code=200)
def buscar_produto(produto_id: int):
    for produto in lista_produtos:
        if produto["id"] == produto_id:
            return {"mensagem": "Produto encontrado!", "produto": produto}
    return {"mensagem": "Produto não encontrado!"}


#Cria um endpoint para cadastrar produtos
@router.post("/", status_code=201)
def cadastrar_produto_endpoint(produto: Produto):
    produto_cadastrado = cadastrar_produto(produto)
    return {"mensagem": "Produto cadastrado com sucesso!", "produto": produto_cadastrado}