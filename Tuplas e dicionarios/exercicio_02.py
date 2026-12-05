# 2. Crie um dicionário de um produto (nome, preço, estoque). Aumente o preço em 10% e adicione a chave "categoria"

print("|**************************|")
print("|         Listas           |")
print("|         Python           |")
print("|       Exercicio 2.0      |")
print("|**************************|")

produto = {"nome": "GTA VI", "preco" : 450, "estoque" : 100}
# Aumentar o preço em 10%
produto["preco"] = round(produto["preco"] * 1.10)
print(produto["preco"])

# Adicione a chave "categoria"

produto["categoria"] = "Jogo"

print(produto)

for chave, valor in produto.items():
    print(chave, "->", valor)