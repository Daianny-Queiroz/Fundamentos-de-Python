#  Funções 
def somar(n1, n2):
    return n1 + n2 

def subtrair(n1, n2):
    return n1 - n2 

def multiplicar(n1, n2):
    return n1 * n2 

def divisao(n1, n2):
    if n2 == 0 :
    return("Indefinido - divisão por 0")

    else:
    resultado = n1 / n2
    return f"Resultado da Subtração: {resultado:.2f}"
        

import os 
os.system("cls" if os.name == "nt" else "clear")
print()
print()
print("|**************************|")
print("|       Calculadora        |")
print("|         Python           |")
print("|       Versão 1.0         |")
print("|**************************|")
print()
print()

opcao = -1 
while opcao != 0 : 
    print("Menu") 
    print("\t1) Soma")
    print("\t2) Subtração")
    print("\t3) Multiplicação")
    print("\t4) Divisão")
    print("\t0) Sair")

    opcao = int(input("Digite uma opção: ") )

    if opcao == 0 :
        print("Finalizando o programa...")
    elif opcao == 1 :
        print("Soma ")
        n1 = float(input("Digite o primeiro número:  ") )
        n2 = float(input("Digite o segundo número:  ") )
        resultado = somar(n1, n2) #retorno da função somar
        print(f"Resultado da soma: {resultado}")
    elif opcao == 2 :
        print("Subtração")
        n1 = float(input("Digite o primeiro número:  ") )
        n2 = float(input("Digite o segundo número:  ") )
        resultado = subtrair(n1, n2)
        print(f"Resultado da subtração: {resultado}")            
    elif opcao == 3 :
        print("Multiplicação ")
        n1 = float(input("Digite o primeiro número:  ") )
        n2 = float(input("Digite o segundo número:  ") )
        resultado = multiplicar(n1, n2)
        print(resultado) #imprime o texto retornado da função.           
    elif opcao == 4 :
        print("Divisão ")    
        n1 = float(input("Digite o primeiro número:  ") )
        n2 = float(input("Digite o segundo número:  ") )
        resultado = divisao(n1, n2)
        print(f"Resultado da divisão: {resultado: .2f}")  
    else:    
        print("Opção inválida")    