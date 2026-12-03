'''
Exercício 3 — Dependência de usuário
Crie uma dependência chamada verificar_usuario.

Ela deverá:
Receber um parâmetro ativo do tipo bool.

Se o usuário estiver inativo, retornar erro HTTP 403.
Se estiver ativo, retornar "Usuário ativo".
Depois, utilize essa dependência em uma rota /usuario.

'''

from fastapi import FastAPI as fast, HTTPException, Depends
app = fast()

def verificar_usuario(ativo: bool):
    if not ativo:
        raise HTTPException(status_code=403, detail="Usuário inativo")
    return "Usuário ativo"


@app.get("/usuario", status_code=200)
def area_restrita(ativo: bool = Depends(verificar_usuario)):
    return {
        "mensagem": "Bem vindo ao sistema de usuários",
        "status": ativo
    }


'''
Desafio da aula — Protegendo uma API de loja
Desafio prático
Nível intermediário

Imagine que você está desenvolvendo uma API para uma loja virtual.
Sua missão é criar uma dependência que proteja as rotas de clientes e produtos.


Requisitos:
Criar uma função verificar_acesso.
Receber uma chave de acesso.

Validar se a chave é "loja2026".
Retornar erro 401 se a chave estiver incorreta.

Criar as rotas /clientes e /produtos.
Utilizar a mesma dependência nas duas rotas.

Não precisa utilizar banco de dados. Vamos trabalhar somente com FastAPI e Python.

'''