usuario = {}
print (usuario)


usuario = {
    "chaves" : ["Chaves do 8", "24/12/2025", "Recepcao 1"],
    "quico" : ["Quico das flores", "20/12/2017", "RaioX-03"]
}
print (usuario)

usuario["florinda"] = ["Dona Florinda", "24/12/2025", "Recepcao Café"]
print (usuario)

print(usuario.get("quico"))
print(usuario.get("chaves"))
print(usuario.get("florinda"))
