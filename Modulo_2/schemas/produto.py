from pydantic import BaseModel, Field

class Produto(BaseModel):
    nome: str = Field(min_length=3, max_length=100)
    preco: float = Field(gt=0, description="Preço do produto deve ser maior que zero")
    estoque: int = Field(ge=0, description="Estoque do produto deve ser maior ou igual a zero")


#Agora nosso modelo não fica mais dentro de main.py.
