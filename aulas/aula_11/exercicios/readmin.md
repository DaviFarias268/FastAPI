Vamos analisar:
def atualizar_clientes(cliente_id: int, cliente_atualizado: Cliente):


Você tem dois parâmetros, mas eles vêm de lugares diferentes.
1. Primeiro parâmetro: cliente_id: int
cliente_id: int



O FastAPI entende que esse parâmetro vem da URL, porque ele aparece declarado na rota:
@app.put("/clientes/{cliente_id}")



Por exemplo, se você fizer uma requisição:
PUT /clientes/5


O FastAPI pega o número 5 da URL e coloca dentro da variável cliente_id.
2. Segundo parâmetro: cliente_atualizado: Cliente
cliente_atualizado: Cliente



Aqui acontece algo diferente.

Como Cliente é um modelo do Pydantic (provavelmente uma classe que você criou), o FastAPI entende que esse parâmetro deve vir do corpo da requisição (Request Body).

Por exemplo, você envia este JSON:
{
    "nome": "João",
    "email": "joao@gmail.com",
    "idade": 25
}


O FastAPI transforma esse JSON em um objeto do tipo Cliente.

Por isso você consegue acessar:
cliente_atualizado.nomecliente_atualizado.emailcliente_atualizado.idade



3. Visualizando de onde vem cada parâmetro
URL / Path Parameter
cliente_id: int

Vem da URL.
PUT /clientes/5



Request Body
cliente_atualizado: Cliente

Vem do JSON enviado na requisição.
{"nome": "João", "email": "joao@gmail.com", "idade": 25}



4. Mas como o FastAPI sabe disso?
Ele segue algumas convenções:
Tipo do parâmetro	De onde vem
int, str, float, bool	Query Parameter, se não estiver na rota
Parâmetro declarado na rota ({id})	Path Parameter
Modelo Pydantic (Cliente)	Request Body
Header()	Cabeçalho HTTP
Body()	Corpo da requisição
Query()	Parâmetro de consulta

Um detalhe importante: o primeiro parâmetro não é tratado como input por ser o primeiro. Ele é tratado como parâmetro da URL porque seu nome aparece em {cliente_id} na rota.

Se você invertesse a ordem:
def atualizar_clientes(cliente_atualizado: Cliente, cliente_id: int):



Funcionaria exatamente da mesma maneira!

Resumindo: o FastAPI não diferencia os parâmetros pela posição, mas sim pelo nome, tipo e pelas declarações que você utiliza.