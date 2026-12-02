#Separando as regras de negócio com Services

'''
Agora chegamos a uma parte muito importante do Backend.
Imagine que nossa API precisa cadastrar um produto.
Poderíamos colocar toda a lógica dentro da rota. Mas isso mistura duas responsabilidades:
Receber a requisição HTTP.
Executar as regras de negócio.
Vamos separar essas responsabilidades.
'''

#services/produto_service.py

produtos = []

def cadastrar_produto(produto):

    cadastra_produto = {
        "id": len(produtos) + 1,
        "nome": produto.nome,
        "preco": produto.preco,
        "estoque": produto.estoque
    }

    produtos.append(cadastra_produto)

    return cadastra_produto

def buscar_produto(produto_id):
    for produto in produtos:
        if produto["id"] == produto_id:
            return produto
    return None

#Agora voltando no arquivo routes/produtos.py, vamos importar a função cadastrar_produto do arquivo services/produto_service.py.
#Na rota, importamos a função:
