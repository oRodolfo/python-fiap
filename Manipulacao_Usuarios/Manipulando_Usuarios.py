from Manipulacao_listas_dicionario_tupla.funcoes import *

usuarios = {}
opcao = perguntar()

while opcao == "1" or opcao == "2" or opcao == "3" or opcao == "4":
    if opcao == "1":
        inserir(usuarios)
        salvarInfo(usuarios)
    opcao = perguntar()

    if opcao == "4":
        listarUsuarios(usuarios)
    opcao = perguntar()
