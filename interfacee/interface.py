from time import sleep

def linha():
    print("~"*40)

def menuInicialização():

    linha()
    print("Bem Vindo ao Nosso Sistema de Caixa")
    linha()

def menuPrincipal():

    print("1 - Adiconar Fundos")
    print("2 - Retirar Fundos")
    print("3 - Mostrar Fundos")
    print("0 - Sair")
    a = input("O que você deseja acessar: ")
    linha()
    sleep(1)


    return a