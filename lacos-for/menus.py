# limpar a tela do python
import os 
os.system("cls" if os.name == "nt" else "clear")
print()
print()
print("|**************************|")
print("|    Programa Menu         |")
print("|         Python           |")
print("|       Versão 1.0         |")
print("|**************************|")
print()
print()
# criar um menu de opções 
    # escolha uma opção:
    #  1) Somar Total
    #  1) Tabuada
     
# Desenha o Menu
print("Escolha uma opção: ")
print("\t 1) Soma Total")
print("\t 2) Tabuada")
opcao = int(input ("Opção: ") ) #captura a opção que o usuário digitar

if opcao == 1 :
    print("Você escolheu a opção 1")
    # Variável guardavalores temporariamente
    total = 0

    for x in range(1, 3) :
        n = int(input("Digite um número: "))#7
        #         5      7
        total = total + n

    print(f"Soma total: {total}")
else : 
    print("Você escolheu a opção 2")
    for tabuada in range(1, 11) :
        print(f"Tabuada do {tabuada}")
        print()
        for i in range(1, 11) :
            print(f"{tabuada} x {i} = {tabuada * i}" )
    print()