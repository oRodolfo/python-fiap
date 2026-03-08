with open("primeiro_arquivo.txt", "w") as arquivo:
    arquivo.write("\n Nome: Rodolfo")
    arquivo.write("\n Email: rodolfo@gmail.com")
    arquivo.write("\n Empresa: Tebe Sensores")
    arquivo.write("\n Cargo: Estagio FullStack Python + React")


with open("primeiro_arquivo.txt", "r") as arquivo:
    conteudo = arquivo.readline()
    for linha in arquivo.readlines():
        print(linha)