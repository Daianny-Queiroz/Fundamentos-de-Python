print("|**************************|")
print("|         Listas           |")
print("|         Python           |")
print("|        Exemplos          |")
print("|**************************|")

# nome = "Nicolas"
# nome = "Brenda"

# nomes = ["Nicolas", "Brenda", "Eduardo"]
# # Nicolas = 0
# # Brenda = 1
# # Eduardo = 2

# aleatorios = [1.45, 34, "teste"]

#cada item da lista representa um indice

#------------- MANIPULAÇÃO DE LISTAS ---------------

#criar uma lista
frutas = ["maça", "banana", "abóbora", "tomate", "morango"]

print(frutas)
print(*frutas)
print(*frutas, sep = ", 😁")
print(f"A fruta do indice 2 é: {frutas[2]}")

#adicionar um item NO FIM DA LISTA
frutas.append("Pera")

#incluir um item EM QUALQUER LUGAR DA LISTA
frutas.insert(3, "Carambola")

#excluir 1 item da lista
frutas.remove("banana")
frutas.pop(0)
#sort -> ele prioriza as letras maiusculas
frutas.sort(key=str.lower)
#['Carambola', 'Pera', 'abóbora', 'morango', 'tomate']
print(frutas)
# Quero imprimir a quantidade de itens da minha lista 
print(len(frutas))

# trabalhando com lista e laço 

itens_compra = ["árvore de natal","bolinhas", "pisca pisca"]

print(itens_compra)

for item in itens_compra :
    print("rodou")
    