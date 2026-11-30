#FastAPI: validação de dados com Pydantic

'''
Mas existe um problema que precisamos resolver.
Imagine que alguém tente cadastrar este produto:
{
    "nome": "",
    "preco": -500,
    "estoque": -10
}

'''

'''
Objetivos da aula
Ao terminar, você deverá conseguir:
Criar validações com Pydantic.
Utilizar Field().
Definir valores mínimos e máximos.
Validar textos e números.
Criar validações personalizadas.
Melhorar a segurança dos cadastros da API.

'''

'''
from pydantic import BaseModel

class Produto(BaseModel):
    nome: str
    preco: float
    estoque: int
Ele define os tipos de dados esperados.
Porém, existe uma diferença importante:
preco: float verifica se o preço é numérico.
Não verifica se o preço é maior que zero.

'''

#Conhecendo o Field()

'''O Pydantic possui uma ferramenta chamada Field().
Ela permite estabelecer regras para os atributos de uma classe.
'''

from pydantic import BaseModel, Field, EmailStr

class Produto(BaseModel):
    nome:str = Field(min_length=3,max_length=50) #Como o nome do produto não pode ser vazio, usamos min_length=3 (mínimo de 3 caracteres)
    preco:float = Field(gt=0, description="O preço deve ser maior que zero") #Como o preço não pode ser negativo, usamos gt=0 (greater than zero)
    estoque:int = Field(ge=0, description="O estoque não pode ser negativo")# Como o estoque não pode ser negativo, usamos ge=0 (greater or equal to zero)

'''
Parâmetro
Significado
min_length=3
Mínimo de 3 caracteres

max_length=100
Máximo de 100 caracteres

gt=0
Maior que zero

ge=0
Maior ou igual a zero

lt=100
Menor que 100

le=100
Menor ou igual a 100

'''

#Validando emails

'''
Agora vamos trabalhar com clientes.
Imagine que seu sistema recebe:
{
    "nome": "Carlos",
    "email": "carlosgmail.com",
    "idade": 25
}

'''

#Podemos utilizar o tipo EmailStr do Pydantic.

#Primeiro, instale a dependência:

#pip install "pydantic[email]"


class Cliente(BaseModel):
    nome:str = Field(min_length=3,max_length=50)
    email:EmailStr
    idade:int = Field(ge=18, description="A idade deve ser maior ou igual a 18 anos")

#Criando validações personalizadas

'''
Às vezes, as regras que precisamos não são atendidas apenas pelo Field().
Imagine que nossa loja não permita produtos com nomes que contenham apenas espaços.
Podemos criar uma validação personalizada utilizando field_validator.
Observe:
from pydantic import BaseModel, Field, field_validator

class Produto(BaseModel):
    nome: str = Field(min_length=3)
    preco: float = Field(gt=0)
    estoque: int = Field(ge=0)

    @field_validator("nome")
    @classmethod
    def validar_nome(cls, valor):

        if not valor.strip():
            raise ValueError("O nome não pode estar vazio")

        return valor.strip()

'''

'''
Entendendo o código:

@field_validator("nome")
Informa que queremos validar o campo nome.

@classmethod
Define um método de classe, recebendo a própria classe como primeiro argumento.

valor.strip()
Remove espaços no começo e no final do texto.

raise ValueError()
Interrompe a validação e informa que o valor não é permitido.

return valor.strip()
Devolve o texto validado e sem espaços nas extremidades.

Essa técnica é muito utilizada quando desenvolvemos APIs que recebem dados de usuários.

'''
