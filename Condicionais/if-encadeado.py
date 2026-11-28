# limpar a tela do python
import os 
os.system("cls" if os.name == "nt" else "clear")
# Programa viagem ao parque 
print()
print()
print("|**************************|")
print("|    Programa Viagem       |")
print("|         Python           |")
print("|       Versão 1.0         |")
print("|**************************|")
print()
print()

# Dirigir o próprio veículo 
# Ir de uber
# Carona
# Ônibus
# Moto
# Bicicleta
# Opção inválida

print("Menu: ")
print("\t1) Carro Próprio")
print("\t2) Uber")
print("\t3) Carona")
print("\t4) Ônibus")
print("\t5) Metrô")
print("\t6) Moto")
print("\t7) Bicicleta")
opcao = int(input ("Ecolha qual a opção: ") )

if opcao == 1 :
    print("Você escolheu ir de carro próprio")
elif opcao == 2 : 
    print("Você escolheu ir de uber")
elif opcao == 3:
    print("Você escolheu ir de carona")
elif opcao == 4:
    print("Você escolheu ir de ônibus")
elif opcao == 5:
    print("Você escolheu ir de metrô")
elif opcao == 6:
    print("Você escolheu ir de moto")
elif opcao == 7:
    print("Você escolheu ir de bicicleta")    
else: 
    print("Opção inválida")
print()
