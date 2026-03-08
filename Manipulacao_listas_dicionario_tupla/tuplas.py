usuarios={}
emails=["rodolfo@gmail.com", "rodolfo@hotmail.com"]
tupla = list(enumerate(emails))
for chave in range(0,len(tupla)):
    print("Email: ", tupla[chave][1])
    usuarios[tupla[chave]]=[input("Digite o nome"), input("Digite o nível")]

for chave, dado in usuarios.items():
    print("USUARIO: ", chave[0])
    print("EMAIL: ", chave[1])
    print("NOME: ", chave[0])
    print("NIVEL: ", chave[1])