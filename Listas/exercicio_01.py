# 1. Crie uma lista com 5 frutas. Adicione mais uma no final, remova a segunda e mostre a lista final.

print("|**************************|")
print("|         Listas           |")
print("|         Python           |")
print("|       Exercicio 1.0      |")
print("|**************************|")

frutas = ["abacaxi", "manga", "banana", "uva", "morango"]
frutas.append("mexerica")
frutas.pop(2) #remover a fruta em específico
print(frutas)
