
from fastapi import FastAPI as fast
from routes import clientes

app = fast()

#Cria um router para a rota /clientes
app.include_router(clientes.router, prefix="/clientes", tags=["Clientes"])

@app.get("/")
def root():
    return {"Mensagem": "API funcionando!"}

