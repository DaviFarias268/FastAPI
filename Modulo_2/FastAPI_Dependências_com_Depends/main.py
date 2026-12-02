
'''
Agora vamos aprender um recurso muito utilizado em projetos profissionais: dependências do FastAPI.
Imagine que você tenha várias rotas que precisam verificar se o usuário está autorizado a acessar o sistema. Em vez de repetir essa verificação em todas elas, podemos criar uma função e reutilizá-la.

'''

'''
Uma dependência é uma função que o FastAPI executa antes de executar determinada rota.
Ela pode:
Verificar se um usuário está autorizado.
Validar uma chave de acesso.
Recuperar informações de um usuário.
Fornecer configurações para uma rota.
Compartilhar funcionalidades entre várias rotas.

'''

'''
Imagine uma API de uma loja:
Usuário solicita acesso
GET /pedidos
Dependência verifica o token
O acesso está autorizado?
Sim
Executa a rota
Não
Retorna erro 401

'''

# Conhecendo o Depends()

from fastapi import FastAPI as fast, HTTPException, Depends 

app = fast()

def verificar_token(token:str):
    if token != "abc123":
        raise HTTPException(status_code=401,detail = "Token invalido")

    return token

@app.get("/area-restrita")
def area_restrita(token_validado: str = Depends(verificar_token)):
    return {
        "mensagem": "Acesso permitido!",
        "token": token_validado
    }

'''
Primeiro: nossa dependência
def verificar_token(token: str):
    if token != "abc123":
        raise HTTPException(
            status_code=401,
            detail="Token inválido"
        )

    return token
Essa função recebe um token e verifica se ele é válido.
Se estiver errado, retorna erro 401.
Se estiver correto, devolve o token.
Segundo: utilizando Depends
token_validado: str = Depends(verificar_token)
Aqui acontece algo importante!
O Depends() informa ao FastAPI que ele deve executar a função verificar_token antes de executar a rota.
O valor retornado pela dependência fica disponível em token_validado.

'''
@app.get("/perfil")
def perfil(token: str = Depends(verificar_token)):
    return {"mensagem": "Perfil autorizado"}


@app.get("/pedidos")
def pedidos(token: str = Depends(verificar_token)):
    return {"mensagem": "Pedidos autorizados"}


@app.get("/produtos")
def produtos(token: str = Depends(verificar_token)):
    return {"mensagem": "Produtos autorizados"}
