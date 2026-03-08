import json

#with open("bd.json", "r") as arquivo:
    #dic = json.load(arquivo)
    #for chave,dados in dic.items():
        #print(chave + ":" + str(dados))


dicionario = {
  "RODOLFO": ["RODOLFO", "04/01/2026", "LOGIN"],
  "RIBEIRO": ["RIBEIRO", "10/04/2025", "COMPRA EFETUADA"],
  "ZANCHETTA": ["ZANCHETTA", "25/04/2026", "CADASTRO USUARIO"],
  "JOAO": ["JOAO", "9/12/25", "LOGIN"]
}

with open("bd1.json", "w") as json_file:
    json.dump(dicionario, json_file)