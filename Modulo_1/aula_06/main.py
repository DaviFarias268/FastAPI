"""
Aula 13 - FastAPI: Validação de Dados com Pydantic
Execute com: fastapi dev aulas/aula_13/main.py
Acesse o Swagger em: http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr, field_validator

app = FastAPI(title="Aula 13 - Validação de Dados com Pydantic")


produtos = []
clientes = []


@app.get("/", tags=["Início"])
def inicio():
    return {
        "mensagem": "API da Aula 13 funcionando!",
        "dica": "Acesse /docs para testar as duas formas de validação."
    }


# ------------------------------------------------------------------------------
# TESTE DA FORMA 1: Validação apenas com Field()
# ------------------------------------------------------------------------------

class ProdutoField(BaseModel):
    nome: str = Field(min_length=3, max_length=50, description="Nome entre 3 e 50 caracteres")
    preco: float = Field(gt=0, description="O preço deve ser maior que zero")
    estoque: int = Field(ge=0, description="O estoque não pode ser negativo")


@app.post("/produtos", tags=["Produtos"])
def cadastrar_produto_field(produto: ProdutoField):
    """
    Testa a validação usando apenas Field().
    Nota: Se enviar nome="   " (3 espaços), ele aceita porque tem 3 caracteres.
    """
    novo_produto = {
        "id": len(produtos) + 1,
        "nome": produto.nome,
        "preco": produto.preco,
        "estoque": produto.estoque
    }
    produtos.append(novo_produto)
    return novo_produto


# ------------------------------------------------------------------------------
# TESTE DA FORMA 2: Validação com Field() + @field_validator
# ------------------------------------------------------------------------------
class ProdutoCustomizado(BaseModel):
    nome: str = Field(min_length=3, max_length=50, description="Nome entre 3 e 50 caracteres")
    preco: float = Field(gt=0, description="O preço deve ser maior que zero")
    estoque: int = Field(ge=0, description="O estoque não pode ser negativo")

    @field_validator("nome")
    @classmethod
    def validar_nome(cls, valor):
        if not valor.strip():
            raise ValueError("O nome não pode estar vazio")
        return valor.strip()


@app.get("/produtos", tags=["Produtos"])
def listar_produtos():
    return produtos


# ------------------------------------------------------------------------------
# TESTE EXTRA: Validação de E-mail (EmailStr) e Idade
# ------------------------------------------------------------------------------


class Cliente(BaseModel):
    nome: str = Field(min_length=3, max_length=50, description="Nome entre 3 e 50 caracteres")
    email: EmailStr
    idade: int = Field(ge=18, description="A idade deve ser maior ou igual a 18 anos")

@app.post("/clientes", tags=["Clientes"])
def cadastrar_cliente(cliente: Cliente):
    novo_cliente = {
        "id": len(clientes) + 1,
        "nome": cliente.nome,
        "email": cliente.email,
        "idade": cliente.idade
    }
    clientes.append(novo_cliente)
    return novo_cliente

@app.get("/clientes", tags=["Clientes"])
def listar_clientes():
    return clientes

'''
Seu objetivo Melhor escolha Por quê?
Validar números e tamanhos básicos rápidoField (gt, ge, min_length)
Menos código e mais direto

Bloquear só espaços ou formatar texto	@field_validator	
O Field básico não faz .strip() nem checa espaços vazios
Controlar o texto exato do erro	@field_validator com ValueError	O description do Field não vira mensagem de erro
'''