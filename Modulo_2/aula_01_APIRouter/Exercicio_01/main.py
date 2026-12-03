
from fastapi import FastAPI as fast
from Modulo_2.Exercicios_modulo_2.Exercicio_01.routes import clientes

app = fast()

#Cria um router para a rota /clientes
app.include_router(clientes.router, prefix="/clientes", tags=["Clientes"])

@app.get("/")
def root():
    return {"Mensagem": "API funcionando!"}

