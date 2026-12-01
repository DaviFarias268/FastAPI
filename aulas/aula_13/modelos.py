"""
Modelos de Dados com Pydantic - Aula 13
Aqui estão separadas as duas formas de validar dados no FastAPI:
1. Usando apenas Field() (regras básicas de tamanho e valor)
2. Usando Field() + @field_validator (regras personalizadas em Python)
"""

from pydantic import BaseModel, Field, EmailStr, field_validator


# ==============================================================================
# FORMA 1: Validação usando apenas Field()
# Ideal para regras diretas: tamanho mínimo/máximo, maior que zero, etc.
# ==============================================================================
class ProdutoField(BaseModel):
    nome: str = Field(min_length=3, max_length=50, description="Nome entre 3 e 50 caracteres")
    preco: float = Field(gt=0, description="O preço deve ser maior que zero")
    estoque: int = Field(ge=0, description="O estoque não pode ser negativo")


# ==============================================================================
# FORMA 2: Validação usando Field() + @field_validator (Personalizada)
# Ideal quando o Field() não basta (ex: impedir texto só com espaços "   ").
# ==============================================================================
class ProdutoCustomizado(BaseModel):
    nome: str = Field(min_length=3, max_length=50)
    preco: float = Field(gt=0, description="O preço deve ser maior que zero")
    estoque: int = Field(ge=0, description="O estoque não pode ser negativo")

    @field_validator("nome")
    @classmethod
    def validar_nome(cls, valor: str) -> str:
        # Remove espaços das pontas e verifica se sobrou algum texto
        nome_limpo = valor.strip()
        if not nome_limpo:
            raise ValueError("O nome não pode conter apenas espaços em branco")
        return nome_limpo


# ==============================================================================
# EXTRA: Validação de E-mail com EmailStr
# Requer: pip install "pydantic[email]"
# ==============================================================================
class Cliente(BaseModel):
    nome: str = Field(min_length=3, max_length=50)
    email: EmailStr
    idade: int = Field(ge=18, description="A idade deve ser maior ou igual a 18 anos")
