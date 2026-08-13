import os


def limpar():
    os.system("cls" if os.name == "nt" else "clear")


limpar()

nove_primeiros = input("Digite os noves primeiros digitos do seu CPF: ")
nove_primeiros = nove_primeiros.replace(".", "").replace("-", "")

lista_cpf = []
lista_multiplicada = []


def criacao_lista(nove_primeiros):
    peso = 10
    for numero in nove_primeiros:
        lista_cpf.append(int(numero))
    for i in range(len(lista_cpf)):
        lista_multiplicada.append(lista_cpf[i] * peso)
        peso -= 1


def verificacao(lista_multiplicada):
    calculo_verificacao = 0
    for numero in lista_multiplicada:
        calculo_verificacao += numero
    calculo_verificacao = (calculo_verificacao * 10) % 11
    if calculo_verificacao <= 9:
        print(f"O primeiro dígito do seu CPF é: {calculo_verificacao}")
    else:
        print("O seu resultado é: 0")


def main():
    criacao_lista(nove_primeiros)
    verificacao(lista_multiplicada)


if __name__ == "__main__":
    main()
