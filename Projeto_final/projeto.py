import random

receitas = {
    "Macarronada": ["macarrão", "molho de tomate","queijo"],  
    "Arroz de forno": ["arroz","bacon", "queijo"],
    "Panqueca": ["ovo","farinha","leite", "carne"],
    "Sopa de legumes": ["cenoura, batata, macarrão, madioca, tempero de legumes"], 
    "Omelete": ["ovo", "queijo"],
    
}

# FUNCAO 01: SORTEAR OS PRATOS CONFORME O NÚMERO DE DIAS
# criando a funcao
def sortear_cardapio(dias) :
    # random.sample --> sorteia sem repetição
    #(list(receitas)) --> pega apenas as chaves de receitas
    return random.sample(list(receitas), dias)

# FUNCAO 02: PEGAR O CARDAPIO GERADO/SORTEADO E SALVAR UM TXT
def salvar(cardapio):
    with open("semana.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("CARDÁPIO DA SEMANA: \n") #\n --> pula para a linha de baixo 
        
        for prato in cardapio:
            arquivo.write(f"Prato: ,{prato} \n")
            
try: 
    dias_inseridos_pelo_usuario = int(input("Quantos dias iremos planejar?"))
    # usando minha função sortear cardápios 
    cardapio = sortear_cardapio(dias_inseridos_pelo_usuario)
    
    salvar(cardapio)
    
    
except ValueError: 
    print("Error 👾")