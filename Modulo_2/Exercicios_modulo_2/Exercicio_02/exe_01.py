'''
Exercício 1 — Criando uma dependência
Crie uma função chamada verificar_chave.
Requisitos:
Receber uma chave como parâmetro.
A chave correta será "python2026".
Se estiver errada, retornar erro HTTP 401.
Se estiver correta, retornar a chave.
'''


from fastapi import FastAPI as fast, HTTPException, Depends

app = fast()


def verificar_token(verificar_token: str):
    if verificar_token != "python2026":
        raise HTTPException(status_code= 401, detail= "Token invalido")

    return verificar_token


@app.get("/area-restrita")
def area_restrita(token_validado: str = Depends(verificar_token)):
    return {
        "mensagem": "Acesso permitido!",
        "token": token_validado
    }

'''
Exercício 2 — Duas rotas protegidas
Crie duas rotas:
/clientes
/vendas
As duas devem utilizar a dependência verificar_chave.
Cada rota deve retornar uma mensagem diferente.
'''

@app.get("/cliente", status_code=200)
def area_restrita(token_validado: str = Depends(verificar_token)):
    return {
        "mensagem": "Bem vindo ao sistema de clientes",
        "token": f"Seu {token_validado} está valido"
    }

@app.get("/vendas", status_code=200)
def area_restrita(token_validado: str = Depends(verificar_token)):
    return {
        "mensagem": "Bem vindo ao sistema de vendas",
        "token": f"Seu {token_validado} está valido"
    }