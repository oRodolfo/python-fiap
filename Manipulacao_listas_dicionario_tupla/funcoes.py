def perguntar():
    return input("O que deseja realizar?\n" +
                 "<1> - Para Inserir um usuário\n" +
                 "<2> - Para Pesquisar um usuário\n" +
                 "<3> - Para Excluir um usuário\n" +
                 "<4> - Para Listar um usuário: ").upper()


def inserir(usuarios):
    usuarios[input("Digite o login: ").upper()] = \
        [input("Digite o nome: ").upper(),
         input("Digite a última data de acesso: "),
         input("Qual a última estação acessada: ").upper()]
    salvarInfo(usuarios)


def salvarInfo(usuarios):
    with open("bancodedados.txt", "a") as arquivo:
        for chave, valor in usuarios.items():
            arquivo.write(chave + ": " + str(valor))
            print("\n")


def listarUsuarios(usuarios):
    with open("bancodedados.txt", "r") as arquivo:
        print(arquivo.readlines())

