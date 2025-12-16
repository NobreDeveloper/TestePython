from utils import adicionarEstoque, removerEstoque, controller

def main():
    
    while True:
        print ("""
        1 - Adicionar estoque
        2 - Remover estoque
        3 - Ver histórico de movimentação
        0 - Sair
        """)

        opcao = input("Opção: ")

        if opcao == "1":
            cod = int(input("Código do produto: "))
            qtd = int(input("Quantidade: "))
            adicionarEstoque(cod, qtd)
        elif opcao == "2":
            cod = int(input("Código do produto: "))
            qtd = int(input("Quantidade: "))
            removerEstoque(cod, qtd)
        elif opcao == "3":
            print("Histórico de movimentos")
            for cod, movimentos in controller.items():
                print("Produto {cod}:")
                for move in movimentos:
                    print(f'ID {move['id']} - {move['descricaoMobimento']} | Estoque : {move['estoque']}')
        elif opcao == "0":
            print("Exit")
            break
        else:
            print("Opção inválida")


if __name__ == "__main__":
    main()