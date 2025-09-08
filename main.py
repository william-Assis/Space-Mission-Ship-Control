import os

def menu_principal():
    while True:
        print("__________ Menu __________")
        print("1 - Iniciar nova campanha")
        print("2 - Carregar campanha")
        print("3 - Sair")
       
        valor_menu = input("Digite sua escolha!: ").strip()
        if valor_menu in ("1","2","3"):
            return valor_menu
        else:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("Valor digitado está invalido, Por favor, digite apenas opções informadas no menur.\n")

menu_principal() 