'''
Desafio — API de gerenciamento de produtos
Desafio da aula
Agora vamos reunir tudo que aprendemos até aqui.
Sua missão é construir uma API de gerenciamento de produtos.
Requisitos:
Criar uma lista inicial com cinco produtos.
Criar um modelo Produto utilizando Pydantic.
Implementar GET para listar produtos.
Implementar GET para buscar produto por ID.
Implementar POST para cadastrar produto.
Implementar PUT para atualizar produto.
Implementar DELETE para excluir produto.
Retornar mensagens quando o produto não existir.

Regras adicionais:
Cada produto deve possuir um ID.
O ID deve ser gerado automaticamente no cadastro.
Não permita que uma atualização altere o ID do produto.
Teste todas as operações no Swagger.
Não utilize banco de dados ainda.

'''
from fastapi import FastAPI as fast
from pydantic import BaseModel

