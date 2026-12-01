from pydantic import BaseModel, field_validator

class Produto(BaseModel):
    nome: str
    preco: float
    quantidade: int

    @field_validator("nome")
    def validar_nome(cls, nome):
        if len(nome) < 3 or " " in nome:
            raise ValueError("O nome do produto deve ter pelo menos 3 caracteres e sem espaços .")
        return nome

    @field_validator("preco")
    def validar_preco(cls, preco):
        if preco <= 0:
            raise ValueError("O preço do produto deve ser maior que zero.")
        return preco

    @field_validator("quantidade")
    def validar_quantidade(cls, quantidade):
        if quantidade <= 0:
            raise ValueError("A quantidade do produto não pode ser negativa.")
        return quantidade
    