# 🏗️ Módulo 2 — Arquitetura Modular no FastAPI

Neste módulo, o código deixou de ficar todo em um único arquivo e passou a ser dividido em **camadas organizadas**, exatamente como em projetos reais de mercado.

---

## 📁 Como as pastas se comunicam

```text
Modulo_2/
├── main.py                  # Ponto de entrada: liga o FastAPI e conecta as rotas
├── schemas/
│   └── produto.py           # Molde dos dados (Pydantic) - o que entra e sai da API
├── routes/
│   └── produtos.py          # Portas de entrada (URLs: GET, POST, PUT, DELETE)
└── services/
    └── produto_service.py   # Regras de negócio (onde a lógica e os dados acontecem)
```

---

## 💡 Explicação Fácil de Cada Camada

1. **`schemas/` (O Contrato / Validação):**
   * Define **como os dados devem ser** (ex: `nome` é texto, `preco` é maior que zero).
   * Se o usuário mandar algo errado, o Schema barra automaticamente antes mesmo de chegar na lógica.

2. **`routes/` (O Garçom / Porteiro):**
   * Recebe os pedidos da internet (`GET`, `POST`, `PUT`, `DELETE`).
   * Não faz cálculos nem guarda dados: apenas recebe o pedido, passa para o `service` e devolve a resposta.

3. **`services/` (A Cozinha / Cérebro):**
   * Onde fica a **regra de negócio**: cadastrar na lista, buscar por ID, atualizar preço, deletar, etc.
   * Mantém o código limpo e fácil de dar manutenção.

4. **`main.py` (O Gerente):**
   * Cria o aplicativo `FastAPI()` e conecta todos os arquivos de `routes/` usando `app.include_router(...)`.

---

## 🚀 Como Executar

Na pasta raiz `API/`, rode:
```bash
fastapi dev Modulo_2/main.py
```

Depois acesse o Swagger UI para testar:
* **http://127.0.0.1:8000/docs**
