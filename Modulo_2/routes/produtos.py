
from fastapi import APIRouter as rt
from schemas.produto import Produto
from services.produto_service import cadastrar_produto

router = rt()

@router.get("/")
def listar_produtos():
    return {"mensagem": f"Listando produtos! produtos cadastrados."}

@router.get("/{produto_id}")
def buscar_produto(produto_id: int):
    return {"mensagem": f"Buscando produto de id {produto_id}!"}

@router.post("/")
def cadastrar_produto(produto: Produto):
    return {"mensagem": f"Produto {produto.nome} cadastrado com sucesso!"}

@router.post("/")
def cadastrar_produto(produto: Produto):
    produto_cadastrado = cadastrar_produto(produto) # Chamando a função do arquivo services/produto_service.py
    return {"mensagem": f"Produto {produto_cadastrado['nome']} cadastrado com sucesso!", "produto": produto_cadastrado}

'''
APIRouter()
Cria um grupo de rotas.[

router.get()
Registra uma rota nesse grupo.
'''

