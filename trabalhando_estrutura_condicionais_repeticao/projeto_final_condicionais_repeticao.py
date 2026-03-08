opcao = 0

while opcao != 0:
    print("1 - RECEBER UM ELOGIO")
    print("2 - CALCULANDO FATORIAL")
    print("3 - SAIR DO SISTEMA")

    if(opcao == 1):
        print("ME LIVREI DA MALDICAO!")
    elif(opcao == 2):
        numero = int(input("Digite um numero inteiro: "))
        fat = numero

        for valor in range(1, numero, 1):
            fat = fat * valor

        print(f"valor fatorial {fat}")

    else:
        print("Digite uma opcao valida!")
        
