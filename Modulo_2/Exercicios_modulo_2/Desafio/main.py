'''
10. Desafio — API Loja organizada
Desafio prático
Agora vamos transformar nossa API Loja em um projeto organizado.
Requisitos:
Criar a estrutura de pastas apresentada na aula.
Separar as rotas de produtos.

Criar o Schema Produto.
Criar um Service para cadastrar produtos.
Implementar GET para listar produtos.
Implementar POST para cadastrar produtos.
Conectar as rotas ao main.py.
Testar tudo no Swagger.

'''


from fastapi import FastAPI
from Modulo_2.Exercicios_modulo_2.Desafio.routes.produto import router as produto_router

app = FastAPI()

app.include_router(produto_router, prefix="/produtos", tags=["Produtos"]) #Cria um router para a rota /produtos

@app.get("/",tags=["Início"], status_code=200)
def root():
    return {"mensagem": "Bem-vindo à API Loja!"}