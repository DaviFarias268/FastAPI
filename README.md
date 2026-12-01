# 🚀 Guia Prático de APIs REST com FastAPI

Este repositório reúne estudos, exercícios e desafios práticos desenvolvidos durante as aulas de Backend com **FastAPI** e **Pydantic**. Toda a estrutura foi organizada em ordem crescente (`aula_01` a `aula_06`) para facilitar a navegação, os estudos e a execução direta pelo terminal.

---

## 📁 Estrutura do Projeto

```text
API/
│
├── aulas/
│   ├── aula_01/                          # Introdução a APIs e rotas GET
│   │   ├── main.py                       # Primeira API, rota inicial e conceitos de rota
│   │   ├── produtos.py                   # Rota de listagem de produtos com GET
│   │   ├── exercicios/                   # Exercícios práticos (exe_01, exe_02, exe_03)
│   │   └── desafio/main.py               # Desafio da aula (API da Loja)
│   │
│   ├── aula_02/                          # Pydantic, Modelos de Dados e POST
│   │   ├── main.py                       # Apresentação do Pydantic e modelo Produto
│   │   ├── produtos.py                   # Cadastro de itens em lista em memória com POST
│   │   ├── exercicios/exe_01.py          # Exercício de cadastro com validação
│   │   └── desafio/main.py               # Desafio de cadastro com modelos tipados
│   │
│   ├── aula_03/                          # Busca, Filtros, Path & Query Parameters
│   │   ├── exemplo/main.py               # Busca por ID e filtros com parâmetros de consulta
│   │   ├── exercicios/exe_01.py          # Exercícios de busca e tratamento de não encontrado
│   │   └── desafio/main.py               # Desafio da aula (Buscas dinâmicas de itens)
│   │
│   ├── aula_04/                          # CRUD Completo (PUT e DELETE)
│   │   ├── explicacao_parametros.md      # Guia visual: Path Parameters vs Request Body
│   │   ├── exemplo/main.py               # Atualização (PUT) e Exclusão (DELETE) de recursos
│   │   ├── exercicios/                   # Exercícios de atualização e exclusão (exe_01, exe_02)
│   │   └── desafio/main.py               # Desafio completo da API com CRUD integrado
│   │
│   ├── aula_05/                          # Códigos HTTP, status_code e HTTPException
│   │   ├── exemplo/main.py               # Uso de status_code e tratamento de erros
│   │   ├── exercicios/                   # Exercícios práticos (exe_01, exe_02, exe_03)
│   │   └── desafio/des.py                # Desafio de respostas HTTP profissionais
│   │
│   └── aula_06/                          # Validação Avançada com Pydantic
│       ├── modelos.py                    # Modelos separados: Field(), @field_validator e EmailStr
│       └── main.py                       # Rotas de teste para cada tipo de validação
│
├── git_sync.bat                          # Script com duplo clique para commit e push automático
├── .gitignore                            # Filtro para ignorar venv, caches e logs
└── README.md                             # Documentação geral e guia de execução
```

---

## 🧠 Mapa Mental dos Métodos HTTP & CRUD

| Método HTTP | Ação CRUD | Finalidade na API | Exemplo de Rota |
| :--- | :--- | :--- | :--- |
| **GET** | Read (Leitura) | Consultar ou listar dados existentes | `GET /produtos` ou `GET /produtos/1` |
| **POST** | Create (Criação) | Enviar novos dados para cadastro via corpo JSON | `POST /produtos` |
| **PUT** | Update (Atualização) | Atualizar ou substituir um recurso existente | `PUT /produtos/1` |
| **DELETE** | Delete (Exclusão) | Remover um registro específico | `DELETE /produtos/1` |

---

## 🔍 Conceitos Fundamentais do FastAPI

### 1. Parâmetros de Rota e Consulta (*Path & Query Parameters*)
* **Path Parameter:** Vem diretamente na URL para identificar um item (`@app.get("/produtos/{produto_id}")`).
* **Query Parameter:** Usado para filtros opcionais na URL (`?nome=mouse&limite=5`).

### 2. Códigos HTTP e Tratamento de Erros (`status_code` e `HTTPException`)
Em vez de retornar apenas mensagens genéricas, usamos códigos HTTP padrão e `HTTPException` para indicar erros reais:
```python
from fastapi import HTTPException

@app.get("/produtos/{produto_id}", status_code=200)
def buscar(produto_id: int):
    if produto_id not in banco:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return banco[produto_id]
```
* `200 OK` / `201 Created`: Sucesso na consulta ou criação.
* `404 Not Found`: Recurso não encontrado.
* `422 Unprocessable Entity`: Erro automático de validação do Pydantic.

### 3. Validação de Dados com Pydantic (`Field()` e `@field_validator`)
* **Forma 1 — Usando `Field()`:** Ideal para regras diretas como tamanho mínimo/máximo e valores numéricos (`min_length`, `max_length`, `gt=0`, `ge=0`).
* **Forma 2 — Usando `@field_validator`:** Ideal para validações personalizadas em Python (ex: impedir nomes com apenas espaços em branco usando `.strip()`).
* **Extra (`EmailStr`):** Validação automática de formato de e-mail (`pip install "pydantic[email]"`).

---

## 🛠️ Como Executar Qualquer API

### 1. Ativar o Ambiente Virtual
No terminal PowerShell aberto na pasta raiz do projeto (`API`):
```powershell
.\venv\Scripts\Activate.ps1
```

### 2. Comandos para Executar as APIs

* **Aula 01 — Introdução / Rotas GET:**
  ```bash
  fastapi dev aulas/aula_01/main.py
  fastapi dev aulas/aula_01/produtos.py
  fastapi dev aulas/aula_01/desafio/main.py
  ```

* **Aula 02 — Modelos Pydantic / POST:**
  ```bash
  fastapi dev aulas/aula_02/main.py
  fastapi dev aulas/aula_02/produtos.py
  fastapi dev aulas/aula_02/desafio/main.py
  ```

* **Aula 03 — Path & Query Parameters / Filtros:**
  ```bash
  fastapi dev aulas/aula_03/exemplo/main.py
  fastapi dev aulas/aula_03/desafio/main.py
  ```

* **Aula 04 — CRUD Completo (PUT e DELETE):**
  ```bash
  fastapi dev aulas/aula_04/exemplo/main.py
  fastapi dev aulas/aula_04/desafio/main.py
  ```

* **Aula 05 — Códigos HTTP e `HTTPException`:**
  ```bash
  fastapi dev aulas/aula_05/exemplo/main.py
  fastapi dev aulas/aula_05/desafio/des.py
  ```

* **Aula 06 — Validação Avançada (`Field()` e `@field_validator`):**
  ```bash
  fastapi dev aulas/aula_06/main.py
  ```

---

## 📑 Documentação Automática Interativa (Swagger UI)

Com qualquer uma das APIs rodando, abra o seu navegador nos seguintes links:
* **Página inicial:** [http://127.0.0.1:8000](http://127.0.0.1:8000)
* **Swagger UI (Teste Interativo):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🔄 Sincronização com o GitHub

Para salvar suas alterações e enviar ao GitHub sem precisar digitar comandos no terminal:
* Basta dar **duplo clique** no arquivo `git_sync.bat`.
* Ele adiciona os arquivos novos, cria o commit e faz o push automaticamente.
