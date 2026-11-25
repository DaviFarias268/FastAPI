from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def inicio():
    return {"mensagem": "Minha primeira API!"}


'''
O que é uma rota?
É um endereço que permite acessar determinada funcionalidade da API.
Por exemplo:

/ → página inicial da API.
/produtos → consulta de produtos.
/clientes → consulta de clientes.

O método GET é utilizado para solicitar informações
'''

'''Executando a API
No terminal, execute:
fastapi dev main.py
Se tudo estiver correto, sua aplicação estará disponível em:
http://127.0.0.1:8000
'''

