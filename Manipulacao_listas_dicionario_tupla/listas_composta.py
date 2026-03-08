equipamentos = []
valores = []
numero_serial = []
departamento = []
resposta = "S"

while resposta == "S":
    equipamentos.append(input("Equipamento: "))
    valores.append(float(input("Valor: ")))
    numero_serial.append(int(input("Numero Serial: ")))
    departamento.append(input("Departamento: "))
    resposta = input("Deseja continuar? [s/n] ").upper()

buscar = input("Qual equipamento deseja buscar? ")
for i in range(0,len(equipamentos)):
    if buscar == equipamentos[i]:
        print("Equipamento: ", equipamentos[i])
        print("Valor: ", valores[i])
        print("Numero Serial: ", numero_serial[i])
        print("Departamento: ", departamento[i])
    