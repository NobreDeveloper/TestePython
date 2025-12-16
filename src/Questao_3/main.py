"""
Faça um programa que a partir de um valor e de uma data de vencimento, calcule o
valor dos juros na data de hoje considerando que a multa seja de 2,5% ao dia.
"""

from datetime import datetime


def main():
    hoje = datetime.now().date()                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               

    valor = int(input("Informe o valor: "))

    vencimento_input = input("Informe a data de vencimento: ")

    vencimento = datetime.strptime(vencimento_input, "%d-%m-%Y").date()

    dias_atraso = (hoje - vencimento).days

    if dias_atraso > 0:
        juros = valor * 0.025 * dias_atraso
        valor_total = valor + juros

        
        print(f'Valor original: R$ {valor:.2f}')
        print(f'Dias de atraso: {dias_atraso}')
        print(f'Juros: R$ {juros:.2f}')
        print(f'Valor total a pagar: R$ {valor_total:.2f}')          
    else:
        print(f'Valor total a pagar: R$ {valor_total:.2f}')


if __name__ == "__main__":
    main()