produtos = []
clientes = []

def cadastrar_produto(produto):
    produto_cadastrado = {
        "id": len(produtos) + 1,
        "nome": produto.nome,
        "preco": produto.preco,
        "quantidade": produto.quantidade
    }
    produtos.append(produto_cadastrado)
    return produto_cadastrado

def cadastrar_cliente(cliente):
    cliente_cadastrado = {
        "id": len(clientes) + 1,
        "nome": cliente.nome,
        "email": cliente.email,
        "idade": cliente.idade
    }
    clientes.append(cliente_cadastrado)
    return cliente_cadastrado
