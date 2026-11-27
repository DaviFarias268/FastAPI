# 🚀 Guia Prático de APIs REST com FastAPI

Este repositório reúne estudos, exercícios e desafios práticos desenvolvidos durante as aulas de Backend com **FastAPI** e **Pydantic**. Toda a arquitetura foi padronizada para permitir testes rápidos e execução direta pelo terminal.

---

## 📁 Estrutura do Projeto

O projeto é organizado por aulas temáticas, seguindo a evolução natural da construção de uma API REST completa (CRUD):

```text
API/
│
├── aulas/
│   ├── aula_08/                          # Introdução a APIs e rotas GET
│   │   ├── main.py                       # Primeira API, rota inicial e conceitos de rota
│   │   ├── produtos.py                   # Rota de listagem de produtos com GET
│   │   ├── exercicios/                   # Exercícios práticos (exe_01, exe_02, exe_03)
│   │   └── desafio/                      # Desafio da aula (API da Loja)
│   │       └── main.py
│   │
│   ├── aula_09/                          # Pydantic, Modelos de Dados e POST
│   │   ├── main.py                       # Apresentação do Pydantic e modelo Produto
│   │   ├── produtos.py                   # Cadastro de itens em lista em memória com POST
│   │   ├── exercicios/                   # Exercícios de cadastro com validação
│   │   └── desafio/                      # Desafio de cadastro com modelos tipados
│   │       └── main.py
│   │
│   ├── aula_10/                          # Busca, Filtros, Path & Query Parameters
│   │   ├── exemplo/                      # Busca por ID e filtros com parâmetros de consulta
│   │   │   └── main.py
│   │   ├── exercicios/                   # Exercícios de busca e tratamento de não encontrado
│   │   │   └── exe_01.py
│   │   └── desafio/                      # Desafio da aula (Buscas dinâmicas de itens)
│   │       └── main.py
│   │
│   └── aula_11/                          # CRUD Completo (PUT e DELETE)
│       ├── explicacao_parametros.md      # Guia visual: Path Parameters vs Request Body
│       ├── exemplo/                      # Atualização (PUT) e Exclusão (DELETE) de recursos
│       │   └── main.py
│       ├── exercicios/                   # Exercícios de atualização e exclusão
│       │   ├── exe_01.py
│       │   └── exe_02.py
│       └── desafio/                      # Desafio completo da API com CRUD integrado
│           └── main.py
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

## 🔍 Entendendo os Parâmetros no FastAPI

### 1. Parâmetro de Rota (*Path Parameter*)
Vem diretamente na URL para identificar um registro específico:
```python
@app.get("/produtos/{produto_id}")
def buscar_produto(produto_id: int):
    # produto_id é extraído da URL (ex: /produtos/5)
    return {"produto_id": produto_id}
```

### 2. Parâmetro de Consulta (*Query Parameter*)
Usado para filtros, paginação ou buscas opcionais:
```python
@app.get("/produtos")
def filtrar_produtos(nome: str = None, limite: int = 10):
    # Acessado via URL com query string: /produtos?nome=mouse&limite=5
    ...
```

### 3. Corpo da Requisição (*Request Body com Pydantic*)
Usado com `POST` e `PUT` para enviar objetos complexos com validação de tipos automática:
```python
from pydantic import BaseModel

class Produto(BaseModel):
    nome: str
    preco: float
    estoque: int

@app.post("/produtos")
def cadastrar(produto: Produto):
    # O FastAPI valida os campos e converte o JSON recebido em um objeto Python
    return produto
```

### 4. Misturando Path Parameter + Request Body (Atualizações com `PUT`)
```python
@app.put("/produtos/{produto_id}")
def atualizar(produto_id: int, produto: Produto):
    # produto_id -> Vem da URL (/produtos/1)
    # produto    -> Vem do corpo JSON da requisição
    ...
```

---

## 🛠️ Como Executar Qualquer API

### 1. Ativar o Ambiente Virtual
No terminal PowerShell aberto na pasta raiz do projeto (`API`):
```powershell
.\venv\Scripts\Activate.ps1
```

### 2. Comandos para Executar as APIs

Utilize o comando `fastapi dev` apontando para o arquivo desejado:

* **Aula 08 - Introdução / Rotas GET:**
  ```bash
  fastapi dev aulas/aula_08/main.py
  fastapi dev aulas/aula_08/produtos.py
  fastapi dev aulas/aula_08/desafio/main.py
  ```

* **Aula 09 - Modelos Pydantic / POST:**
  ```bash
  fastapi dev aulas/aula_09/main.py
  fastapi dev aulas/aula_09/produtos.py
  fastapi dev aulas/aula_09/desafio/main.py
  ```

* **Aula 10 - Path & Query Parameters / Filtros:**
  ```bash
  fastapi dev aulas/aula_10/exemplo/main.py
  fastapi dev aulas/aula_10/desafio/main.py
  ```

* **Aula 11 - CRUD Completo (PUT e DELETE):**
  ```bash
  fastapi dev aulas/aula_11/exemplo/main.py
  fastapi dev aulas/aula_11/desafio/main.py
  ```

---

## 📑 Documentação Automática Interativa (Swagger UI)

Com qualquer uma das APIs rodando, abra o seu navegador nos seguintes links:
* **Página inicial:** [http://127.0.0.1:8000](http://127.0.0.1:8000)
* **Swagger UI (Teste Interativo de todas as rotas):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **ReDoc (Documentação alternativa detalhada):** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🔄 Sincronização com o GitHub

Para salvar suas alterações e enviar ao GitHub sem precisar digitar comandos no terminal:
* Basta dar **duplo clique** no arquivo `git_sync.bat`.
* Ele adiciona os arquivos novos, cria o commit e faz o push automaticamente.
