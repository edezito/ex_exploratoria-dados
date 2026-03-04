from estatistica import exercicios_desvio_padrao, exercicios_media_moda_mediana
from porcentagem import porcentagem


def menu_estatistica():
    while True:
        print("\n=== ESTATÍSTICA ===")
        print("1 - Média, moda e mediana")
        print("2 - Desvio padrão")
        print("0 - Voltar")
        try:
            opc = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite um número válido.")
            continue
        if opc == 0:
            break
        elif opc == 1:
            exerc = exercicios_media_moda_mediana()
            exerc.exercicio_01()
        elif opc == 2:
            exerc = exercicios_desvio_padrao()
            exerc.exercicio_02()
        else:
            print("Opção inválida. Tente novamente.")


def menu_porcentagem():
    while True:
        print("\n=== PORCENTAGEM ===")
        print("1 - Exercício 1")
        print("2 - Exercício 2")
        print("3 - Exercício 3")
        print("4 - Exercício 4")
        print("5 - Exercício 5")
        print("6 - Exercício 6")
        print("0 - Voltar")
        try:
            opc = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite um número válido.")
            continue
        if opc == 0:
            break
        p = porcentagem()
        if 1 <= opc <= 6:
            getattr(p, f"exercicio_0{opc}")()
        else:
            print("Opção inválida. Tente novamente.")


def main():
    while True:
        print("\n##### MENU PRINCIPAL #####")
        print("1 - Estatística")
        print("2 - Porcentagem")
        print("0 - Sair")
        try:
            escolha = int(input("Selecione um módulo: "))
        except ValueError:
            print("Digite um número válido.")
            continue
        if escolha == 0:
            print("Saindo...")
            break
        elif escolha == 1:
            menu_estatistica()
        elif escolha == 2:
            menu_porcentagem()
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()