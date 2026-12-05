
print("|**************************|")
print("|         Listas           |")
print("|         Python           |")
print("|       Exercicio 3.0      |")
print("|**************************|")

agenda = {
    "Ana": "11 9999-9999",
    "Gustavo": "11 8888-8888",
    "Heitor": "11 7777-7777"
    
}

nome = input("Insira o nome de um usuário: ")

telefone = agenda.get(nome, "Contato não encontrado 😢").strip().capitalize()

print(telefone)