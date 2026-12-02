#FastAPI: organização profissional de projetos com APIRouter

'''
api_loja/
│
├── main.py
│
├── routes/
│   ├── __init__.py
│   └── produtos.py
│
├── schemas/
│   ├── __init__.py
│   └── produto.py
│
└── services/
    ├── __init__.py
    └── produto_service.py
'''

#Essa é a forma mais profissional de organizar os arquivos de um projeto com FastAPI

'''
Para que servem esses arquivos?

Arquivo	Responsabilidade:
main.py	Inicializar o FastAPI

routes/produtos.py	Rotas de produtos

schemas/produto.py	Validação dos dados

services/produto_service.py	Regras de negócio
'''

#Os arquivos __init__.py ajudam a organizar os diretórios como pacotes Python.

# Conhecendo o APIRouter

'''
Até agora utilizamos:
app = FastAPI()
E criamos rotas diretamente:

@app.get("/produtos")
def listar_produtos():
    return []

Mas existe uma ferramenta chamada APIRouter.
Ela permite criar grupos de rotas separados da aplicação principal.
Imagine que temos:
Rotas de produtos.
Rotas de clientes.
Rotas de funcionários.
Cada grupo pode ficar em seu próprio arquivo.

'''

#Criando nosso primeiro Router

#routes/produtos.py

#Conectando o Router ao FastAPI

from fastapi import FastAPI as fast
from Modulo_2.Exemplo_01.routes import produtos

app = fast()
app.include_router(produtos.router,prefix="/produtos", tags=["Produtos"])

@app.get("/")
def home():
    return {"mensagem": "A loja está funcionando!"}


'''
O que aconteceu?
Utilizamos:
app.include_router()
Essa função conecta o grupo de rotas à aplicação principal.

O parâmetro prefix define um caminho inicial para todas as rotas daquele grupo.
Como utilizamos:
prefix="/produtos"

E no arquivo produtos.py temos:
@router.get("/")
A rota final será:
GET /produtos/
E a outra:
GET /produtos/{produto_id}
O parâmetro tags organiza as rotas visualmente no Swagger.
'''


#Separando os modelos com Pydantic

