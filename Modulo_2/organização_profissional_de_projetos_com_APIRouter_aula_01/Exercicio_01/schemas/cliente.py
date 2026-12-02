'''
Exercício 2 — Criando um Schema
Crie:
schemas/cliente.py
Crie uma classe Cliente utilizando Pydantic.

Atributos:
Nome: mínimo de três caracteres.
Email: formato válido.
Idade: maior ou igual a 18.

'''
from pydantic import BaseModel,EmailStr, Field


class Cliente(BaseModel):
    nome:str = Field(min_length=3, max_length=50, description="O nome deve ter no mínimo 3 caracteres e no máximo 50 caracteres")
    email:EmailStr = Field(description="O email deve ser válido")
    idade:int = Field(ge=18, description="A idade deve ser maior ou igual a 18 anos")
