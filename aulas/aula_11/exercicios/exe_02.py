'''
Exercício 2 — Excluir funcionários
Crie uma rota:
DELETE /funcionarios/{funcionario_id}
Ela deverá:
Receber o ID.
Procurar o funcionário.
Excluir o registro.
Retornar uma mensagem de confirmação.

'''

from fastapi import FastAPI as fast
from pydantic import BaseModel

class Funcionario(BaseModel):
    nome:str
    cargo:str
    salario:float

app = fast()

funcionarios = [{
    "id": 1,
    "nome": "João",
    "cargo": "Desenvolvedor",
    "salario": 5000.0
}, {
    "id": 2,
    "nome": "Maria",
    "cargo": "Designer",
    "salario": 4500.0
}, {
    "id": 3,
    "nome": "Pedro",
    "cargo": "Gerente",
    "salario": 6000.0
}]

@app.delete("/funcionarios/{funcionario_id}")
def excluir_funcionario(funcionario_id:int):
    for funcionario in funcionarios:
        if funcionario["id"] == funcionario_id:
            funcionarios.remove(funcionario)
            return {"mensagem": "Funcionário excluído com sucesso!"}
        
    return {"mensagem": "Funcionário não encontrado."}

'''
Exercício 3 — Verificação
Depois de atualizar ou excluir um registro, consulte a lista novamente.
Verifique se a alteração realmente aconteceu.

'''

@app.get("/funcionarios")
def listar_funcionarios():
    return funcionarios