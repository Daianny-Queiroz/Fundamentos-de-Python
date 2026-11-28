# 24) Faça um programa que imprima na tela a tabuada de 1 a 10.
print()
print()
print("|**************************|")
print("|    Programa Números      |")
print("|         Tabuada          |")
print("|       Versão 1.0         |")
print("|**************************|")
print()
print()
# Entrada
numero = int( input("Digite um número: ") )
# Processamento/Saída
print(f"Tabuada do {numero}")
print()
for x in range(1, 11) :
    print(f"{numero} x {x} = {numero * x}" )
    