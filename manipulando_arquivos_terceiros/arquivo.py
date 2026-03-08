basedados = []
with open('iris.data', 'r') as arquivo:
    for registro in arquivo.readlines():
        basedados.append(registro.split(","))

print(basedados)
print(f"PETAlA 1: {basedados[0][0]}, PETALA 1: {basedados[0][1]}")
print(f"PETALA 2: {basedados[0][2]}, PETALA 2: {basedados[0][3]}")
print(f"TIPO: {basedados[0][4]}")