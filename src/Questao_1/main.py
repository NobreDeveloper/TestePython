"""
Vendas abaixo de R$100,00 não gera comissão
Vendas abaixo de R$500,00 gera 1% de comissão
A partir de R$500,00 gera 5% de comissão
"""

import json


with open("./data/vendas.json", "r", encoding="utf-8") as arquivo:
    data = json.load(arquivo)

contador = {}

for item in data["vendas"]:
    vendedor = item["vendedor"]
    valor = item["valor"]

    # Calculo da comissao pela lógica
    if valor < 100:
        comissao = 0
    elif valor < 500:
        comissao = valor * 0.01
    else:
        comissao = valor * 0.05

    # Verifica se existe o registro do vendedor no contador e soma o valor, ou, cria o registro do zero
    if vendedor in contador:
        contador[vendedor] += comissao 
    else:
        contador[vendedor] = comissao

for vendedor, total in contador.items():
    print(f"{vendedor}: R$ {total:.2f}")