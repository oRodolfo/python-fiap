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


usuario = {}

opcao = perguntar()

while opcao == "1" or opcao == "2" or opcao == "3" or opcao == "4":
    if opcao == "1":
        inserir(usuario)
    opcao = perguntar()