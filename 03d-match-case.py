# imagina um programa que recebe a escolha do usuario
# 0 -> terminar o programa
# 1 -> entrar no programa
# _:  -> ERRO

escolha_usr = int(input("Digite um numero: "))

match escolha_usr:
    case 0:
        print("Sair do programa")
    case 1:
        print("Entrar no programa")
    case _:
        print("ERRO")


