print("CADASTRO DE DOADORES DE SANGUE")

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura: "))
peso = float(input("Digite seu peso: "))

peso_minimo = peso > 50
idade_minima = idade >= 16

testo_saida = f"""
NOME: {nome}\n
IDADE: {idade}\n
ALTURA: {altura}\n
PESO: {peso}\n
TEM PESO MINIMO PARA DOAR: {peso_minimo}\n
TEM IDADE MINIMA PARA DOAR: {idade_minima}\n
"""
