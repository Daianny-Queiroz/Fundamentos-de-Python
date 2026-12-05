# 3. Dada a lista [3, 8, 1, 9, 4, 7], crie uma nova lista só com os números maiores que 5 (dica: use for e if).

print("|**************************|")
print("|         Listas           |")
print("|         Python           |")
print("|       Exercicio 3.0      |")
print("|**************************|")

numeros = [3, 8, 1, 9, 4, 7]
numero_maiores_cinco = []

for num in numeros : 
    if num > 5:
        numero_maiores_cinco.append(num)
print(numero_maiores_cinco)        