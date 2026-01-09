from interfacee.interface import *
from time import sleep

d = 0

def contador(a=0, b = False, c = False):

    global d

    if b is False and a > 0:
        
        d +=a
  
    elif b is True and a > 0:

        d -= a

    elif a <= 0 and not c:
        print("Digite um valor maior que 0")

    if c:
        print(f"O valor acomulado é: {d}")
        

def controlePrincipal():

    try: 
        
        while True:

            a = menuPrincipal()

            match a:

                case "1":
                    b = float(input("Digite quanto deseja adicionar: "))
                    contador(b)

                case "2":
                    b = float(input("Digite quanto deseja retirar:  "))
                    contador(b, b=True)

                case "3":
                    sleep(1)
                    contador(c=True)

                case "0":
                    return

                case _:
                    print("Opção Inválida!!!")

    except KeyboardInterrupt:
        print("\nINTERROMPENDO SSITEMA!!!")
            