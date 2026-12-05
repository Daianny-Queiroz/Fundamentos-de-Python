# tuplas são listas que são constantes 

tuplas = ()
data_nascimento = (5, 5, 2010)
print(data_nascimento [2])

# desempacotar a tupla 

dia, mes, ano = data_nascimento
print(f"O Pietro nasceu em: {dia}/{mes}/{ano}")

#-----------------DICIONARIO---------------------#

# Lista
nomes = ["Brenda", "Thiago", "Kelvyn"] 

# Dicionário
aluna = {"nome": "Brenda", "idade": 25, "nota": 10} #chave: valor
aluno = {"nome": "Thiago", "idade": 20, "nota": 9.9} #chave: valor

print(aluno.get("idade")) # --> o get serve para consultar alguma informação 
print(aluno.items())

for chave, valor in aluno.items():
    print(chave, "->" , valor)

# Lista + Dicionário
alunos = [
    {"nome": "Thiago", "idade": 20, "nota": 9.9},
    {"nome": "Brenda", "idade": 25, "nota": 10, "email": "brenda@email.com"},
    {"nome": "Kelvyn", "idade": 22, "nota": 8.7}   
]
# lista de dicionarios 

for i in alunos: 
    print(i["nome"], "tirou a nota: " , i["nota"])
    