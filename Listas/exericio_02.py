# 2. Peça ao usuário 4 números, guarde numa lista e mostre a soma.

print("|**************************|")
print("|         Listas           |")
print("|         Python           |")
print("|       Exercicio 2.0      |")
print("|**************************|")

# lista vazia
numeros = []

for i in range(4) :
    num = int(input("Digite um número: "))
    numeros.append(num)
print("A lista é:", numeros)
# Sum --> soamr todos os números da lista
print("A soma dos números da lista é: ", sum(numeros))