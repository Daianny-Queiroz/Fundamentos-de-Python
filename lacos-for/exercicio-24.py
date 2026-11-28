# 24) Faça um programa que imprima na tela a tabuada de 1 a 10.
print()
print()
print("|**************************|")
print("|    Programa Números      |")
print("|     Tabuada 1 a 10       |")
print("|       Versão 1.0         |")
print("|**************************|")
print()
print()
# Entrada
print()
for tabuada in range(1, 11) :
    print(f"Tabuada do {tabuada}")
    print()
    for i in range(1, 11) :
        print(f"{tabuada} x {i} = {tabuada * i}" )
print()