# 🚀 Guia Prático de APIs REST com FastAPI

Este repositório reúne estudos, exercícios, desafios e projetos modulares desenvolvidos durante as aulas de Backend com **FastAPI** e **Pydantic**.

---

## 📁 Estrutura do Projeto

O repositório está dividido em **2 Módulos**:

```text
API/
│
├── Modulo_1/                             # Fundamentos do FastAPI e Pydantic (Aulas 01 a 06)
│   ├── aula_01/                          # Introdução a APIs e rotas GET
│   ├── aula_02/                          # Pydantic, Modelos de Dados e POST
│   ├── aula_03/                          # Busca, Filtros, Path & Query Parameters
│   ├── aula_04/                          # CRUD Completo (PUT e DELETE) + explicacao_parametros.md
│   ├── aula_05/                          # Códigos HTTP, status_code e HTTPException
│   └── aula_06/                          # Validação Avançada (Field(), @field_validator, EmailStr)
│
├── Modulo_2/                             # Arquitetura Profissional em Camadas
│   ├── README.md                         # Explicação fácil de cada camada (Routes, Schemas, Services)
│   ├── main.py                           # Arquivo principal que conecta as rotas
│   ├── routes/produtos.py                # Endpoints da API (GET, POST, PUT, DELETE)
│   ├── schemas/produto.py                # Modelos de validação com Pydantic
│   └── services/produto_service.py       # Regras de negócio e manipulação dos dados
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

## 🔍 Conceitos Fundamentais Aprendidos

### 1. Parâmetros de Rota e Consulta (*Path & Query Parameters*)
* **Path Parameter:** Vem diretamente na URL para identificar um item (`@app.get("/produtos/{produto_id}")`).
* **Query Parameter:** Usado para filtros opcionais na URL (`?nome=mouse&limite=5`).

### 2. Códigos HTTP e Tratamento de Erros (`status_code` e `HTTPException`)
* `200 OK` / `201 Created`: Sucesso na consulta ou criação.
* `404 Not Found`: Recurso não encontrado (usando `raise HTTPException(status_code=404, detail=...)`).
* `422 Unprocessable Entity`: Erro automático de validação do Pydantic.

### 3. Validação de Dados com Pydantic (`Field()` e `@field_validator`)
* **Usando `Field()`:** Regras diretas como tamanho mínimo/máximo e valores numéricos (`min_length`, `max_length`, `gt=0`, `ge=0`).
* **Usando `@field_validator`:** Validações personalizadas em Python (ex: impedir nomes com apenas espaços em branco usando `.strip()`).
* **Extra (`EmailStr`):** Validação automática de formato de e-mail (`pip install "pydantic[email]"`).

### 4. Arquitetura em Camadas (Módulo 2)
* **`schemas/`:** Define o formato e validação dos dados.
* **`routes/`:** Recebe as requisições HTTP e devolve as respostas.
* **`services/`:** Executa a lógica e regras de negócio.
* **`main.py`:** Inicializa o FastAPI e registra as rotas.

---

## 🛠️ Como Executar Qualquer API

### 1. Ativar o Ambiente Virtual
No terminal PowerShell aberto na pasta raiz (`API`):
```powershell
.\venv\Scripts\Activate.ps1
```

### 2. Comandos para Executar as APIs

#### Módulo 1 (Aulas 01 a 06)
* **Aula 01 (Rotas GET):** `fastapi dev Modulo_1/aula_01/main.py`
* **Aula 02 (Pydantic & POST):** `fastapi dev Modulo_1/aula_02/main.py`
* **Aula 03 (Filtros & Parâmetros):** `fastapi dev Modulo_1/aula_03/exemplo/main.py`
* **Aula 04 (CRUD PUT/DELETE):** `fastapi dev Modulo_1/aula_04/exemplo/main.py`
* **Aula 05 (Códigos HTTP):** `fastapi dev Modulo_1/aula_05/exemplo/main.py`
* **Aula 06 (Validação Avançada):** `fastapi dev Modulo_1/aula_06/main.py`

#### Módulo 2 (Arquitetura Modular)
```bash
fastapi dev Modulo_2/main.py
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
