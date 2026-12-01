#Agora vamos aprender algo muito importante: buscar informações específicas dentro de uma API.

#Imagine que sua loja possui 100 produtos. Você não quer retornar todos eles quando alguém deseja consultar apenas o Notebook.

'''
Objetivos da aula
Ao terminar, você deverá conseguir:
Criar rotas com parâmetros.
Utilizar parâmetros de caminho (Path Parameters).
Utilizar parâmetros de consulta (Query Parameters).
Buscar produtos pelo ID.
Filtrar produtos pelo nome.
Retornar mensagens quando um produto não existir.
'''

''' 
Conhecendo os parâmetros de rota
Imagine esta URL:
http://127.0.0.1:8000/produtos/1

O número 1 representa o ID do produto que queremos consultar.
Podemos criar uma rota que receba esse número.

Exemplo:
@app.get("/produtos/{produto_id}")
def buscar_produto(produto_id: int):
    return {"produto_id": produto_id}

Vamos entender:
Código

Significado
{produto_id}
Espaço reservado na URL
produto_id: int
Espera um número inteiro
return
Retorna o resultado

Uma observação: o FastAPI também valida o tipo. Se você enviar texto onde espera um inteiro, ele retornará um erro de validação.

'''
#Buscando um produto pelo ID
from fastapi import FastAPI as fast

app = fast()

produtos = [
    {"id": 1, "nome": "Notebook", "preco": 3500},
    {"id": 2, "nome": "Mouse", "preco": 80},
    {"id": 3, "nome": "Teclado", "preco": 150}
]

#Agora, vamos criar a rota:

@app.get("/produtos/{produto_id}")
def buscar_produto(produto_id:int):

    for produto in produtos:
        if produto["id"] == produto_id:
            return produto
    return {"Mensagem":"Produto nao encontrado"}

'''
Observe o funcionamento:
A pessoa acessa /produtos/2.
A API recebe o número 2.
O for percorre a lista.
O if verifica se o ID corresponde.
Se encontrar, retorna o produto.
'''

#Conhecendo os Query Parameters

'''
Agora imagine que você não conhece o ID do produto, mas sabe seu nome.
Você poderia fazer uma pesquisa assim:

/produtos?nome=Notebook
'''
#========================================>

'''
Identifica um recurso específico pelo caminho.
Path Parameter
/produtos/2

Envia critérios de pesquisa ou filtros pela URL.
Query Parameter
/produtos?nome=Notebook
'''

@app.get("/produtos")
def filtrar_produtos(nome: str):

    resultado = []

    for produto in produtos:
        if nome.lower() in produto["nome"].lower():
            resultado.append(produto)

    return resultado
