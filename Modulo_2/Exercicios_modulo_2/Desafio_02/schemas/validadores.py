from pydantic import BaseModel, EmailStr, Field
from fastapi import HTTPException


class Cliente(BaseModel):
    nome: str = Field(min_length=3, max_length=50)
    email: EmailStr
    idade: int = Field(gt=0, lt=100)


class Produto(BaseModel):
    nome: str = Field(min_length=3, max_length=50)
    preco: float = Field(gt=0)
    quantidade: int = Field(ge=0)


def validar_token(token: str):
    if token != "123":
        raise HTTPException(status_code=401, detail="Token inválido")
    return True