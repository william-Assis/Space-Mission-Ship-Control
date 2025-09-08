import os

recursos = {
    "combustivel": 100,
    "oxigenio": 100,
    "comida": 100,
    "energia": 100,
}


def menu_principal():
    while True:
        print("__________ Menu __________")
        print("1 - Iniciar nova campanha")
        print("2 - Carregar campanha")
        print("3 - Sair")
       
        valor_menu = input("Digite sua escolha!: ").strip()
        if valor_menu in ("1","2","3"):
            if valor_menu == "1":
                 os.system('cls' if os.name == 'nt' else 'clear')
                 mostrar_recurso(recursos)
                 break
        else:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("Valor digitado está invalido, Por favor, digite apenas opções informadas no menur.\n")


def mostrar_recurso(recursos):
    print("Recursos iniciais da nave:")
    print(f"- Combustivel: {recursos['combustivel']}\n- Oxigenio: {recursos['oxigenio']}\n- Comida: {recursos['comida']}\n- Energia: {recursos['energia']}\n")


def retirar_recursos(chave, valor):
        if chave in recursos:
            if recursos[chave] - valor > 0:
                recursos[chave] =- valor
                print(f"Recurso {chave} -{recursos[chave]}")
            else:
                 recursos[chave] = 0
                 print(f"Recurso {chave} chegou a 0")


def adicionar_recursos(chave, valor):
    recursos[chave] =+ valor
    print(f"Recurso {chave} +{recursos[chave]}")
        

menu_principal() 
#mostrar_recurso(recursos)
#retirar_recursos("combustivel",10)
#adicionar_recursos("combustivel",10)