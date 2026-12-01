
from fastapi import APIRouter as rt, HTTPException
from schemas.produto import Produto
from services.produto_service import cadastrar_produto as salvar_produto
from services.produto_service import buscar_produto as obter_produto

router = rt()

@router.get("/")
def listar_produtos():
    return {"mensagem": f"Listando produtos! produtos cadastrados."}

@router.get("/{produto_id}")
def buscar_produto(produto_id: int):
    produto = obter_produto(produto_id)
    if produto is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return produto

@router.post("/")
def cadastrar_produto(produto: Produto):
    produto_cadastrado = salvar_produto(produto)
    return {"mensagem": f"Produto {produto_cadastrado['nome']} cadastrado com sucesso!", "produto": produto_cadastrado}

'''
APIRouter()
Cria um grupo de rotas.[

router.get()
Registra uma rota nesse grupo.
'''

