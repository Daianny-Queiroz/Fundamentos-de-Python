print()
print()
print("|**************************|")
print("|         Funções          |")
print("|         Python           |")
print("|       Versão 1.0         |")
print("|**************************|")
print()
print()

# # definição das funções 
# def saudacao() : 
#     print("Olá, boa tarde! 👍") #função é um bloco de código que pode ser reutilizado

# # código do programa 
# saudacao()

# início
def inicio() : 
    print("Olá, essa é sua primeira função!🥳")

# código da função
inicio()
def imprimeNome(nome): 
    print(f"Nome informado : {nome}")
imprimeNome("Day") 
def nomeCompleto(nome, sobrenome): 
    print(f"Nome: {nome}")
    print(f"Sobrenome: {sobrenome}")
    print(f"Nome completo: {nome} {sobrenome}")
nomeCompleto("Daianny", "Queiroz")

def dobro(n) : 
    print(f"O dobro de {n} é {n*2}")
dobro(5)

# Função com retorno 
def devolveLivro(livro) : 
    return f"Devolução: {livro}"

devolveLivro("Moby Dick")
devolucao = devolveLivro("Moby Dick")
print(devolucao)


def dobro(n) : 
    resultado = n * 2
    return resultado

dobroNumero = dobro(7)
print(f"O dobro é {dobroNumero}")

# Função com retorno ela guarda o valor e você pode seguir com o print.
