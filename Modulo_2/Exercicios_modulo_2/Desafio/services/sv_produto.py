#Crinado um arquivo service, onde vai ficar a logica de negocio, para que o main.py fique mais organizado.

#Cadastrando os produtos, e validando os dados com o schema criado no arquivo validador_produto.py

lista_produtos = []

def cadastrar_produto(produto):

    novo_produto = {
        "id": len(lista_produtos) + 1,
        "nome": produto.nome,
        "preco": produto.preco,
        "quantidade": produto.quantidade
    }

    lista_produtos.append(novo_produto)

    return produto