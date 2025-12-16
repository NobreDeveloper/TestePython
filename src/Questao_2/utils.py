"""
Faça um programa onde eu possa lançar movimentações de estoque dos produtos
que estão no json abaixo, dando entrada ou saída da mercadoria no meu depósito,
onde cada movimentação deve ter:

Um número identificador único.
Uma descrição para identificar o tipo da movimentação realizada

E que ao final da movimentação me retorne a qtde final do estoque do produto
movimentado.
"""

import json

with open("./data/estoque.json", "r", encoding="utf-8") as arquivo:
    data = json.load(arquivo)

controller = {}

idMovimentacao = 1

def adicionarEstoque(cod, quantidade):
    global idMovimentacao
    for item in data["estoque"]:
        if item["codigoProduto"] == cod:
            item["estoque"] += quantidade
            descricao = f'Entrada de {quantidade} unidade(s)'

            movimento = {
                "id": idMovimentacao,
                "codigoProduto": cod,
                "descricaoProduto": descricao,
                "estoque": item["estoque"]
            }

            idMovimentacao += 1

            controller.setdefault(cod, []).append(movimento)

            print(f'Adicionado {quantidade} unidade(s) de {item["descricaoProduto"]} (código {cod})')
            print(f'Estoque: {item["estoque"]}')

            return
            
def removerEstoque(cod, quantidade):
    global idMovimentacao
    for item in data["estoque"]:
        if item["codigoProduto"] == cod:
            if quantidade > item["estoque"]:
                print("Estoque indisponivel")
                return
            else:
                item["estoque"] -= quantidade
                descrica = f'Saida de {quantidade} unidades(s)'
            
            movimento = {
                "id": idMovimentacao,
                "codigoProduto": cod,
                "descricaoProduto": descrica,
                "estoque": item["estoque"]
            }

            idMovimentacao += 1

            controller.setdefault(cod, []).append(movimento)

            print(f'Removido {quantidade} unidade(s) de {item["descricaoProduto"]} (código {cod})')
            print(f'Estoque: {item["estoque"]}')


            return