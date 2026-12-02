'''
Exercício 3 — Criando um Service
Crie:
services/cliente_service.py

Implemente uma função responsável por cadastrar um cliente em uma lista.
Depois, utilize essa função dentro de uma rota POST.

Exercício 3 — Criando um Service
Crie:
services/cliente_service.py
Implemente uma função responsável por cadastrar um cliente em uma lista.
Depois, utilize essa função dentro de uma rota POST.

'''

lista_clientes = []

def cadastrar_cliente(cliente):

    cadastrar_cliente = {
        "id": len(lista_clientes) + 1,
        "nome": cliente.nome,
        "email": cliente.email,
        "idade": cliente.idade
    }

    lista_clientes.append(cadastrar_cliente)

    return cadastrar_cliente
