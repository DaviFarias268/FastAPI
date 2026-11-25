# Curso / Bootcamp Backend - APIs com FastAPI

Estrutura organizada e simplificada para desenvolvimento e testes de APIs.

---

## 📁 Estrutura de Pastas

```text
API/
├── aulas/
│   ├── aula_08/
│   │   ├── main.py              # Introdução a rotas e FastAPI
│   │   ├── produtos.py          # Exemplo de listagem de produtos
│   │   ├── exercicios/          # Exercícios práticos da aula
│   │   │   ├── exe_01.py
│   │   │   ├── exe_02.py
│   │   │   └── exe_03.py
│   │   └── desafio/             # Desafio da aula (API da Loja)
│   │       └── main.py
│   │
│   └── aula_09/
│       └── main.py              # Modelos, Pydantic e POST
│
├── venv/                        # Ambiente virtual Python
└── README.md                    # Documentação e atalhos de execução
```

---

## 🚀 Como Executar as APIs

Certifique-se de estar com o ambiente virtual ativo no terminal:
```powershell
.\venv\Scripts\Activate.ps1
```

### 1. Aula 08 - Introdução
```bash
fastapi dev aulas/aula_08/main.py
```

### 2. Aula 08 - Produtos
```bash
fastapi dev aulas/aula_08/produtos.py
```

### 3. Aula 08 - Desafio da Loja
```bash
fastapi dev aulas/aula_08/desafio/main.py
```

### 4. Aula 09 - Modelos e POST
```bash
fastapi dev aulas/aula_09/main.py
```

---

## 📌 Documentação Interativa (Swagger)
Assim que a API estiver rodando, acesse no navegador:
* **API:** http://127.0.0.1:8000
* **Swagger UI (Docs):** http://127.0.0.1:8000/docs
