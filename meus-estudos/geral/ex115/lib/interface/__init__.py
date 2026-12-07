def cabeçalho(txt):
    print("="*30)
    print(txt.center(30))
    print("="*30)

def menu(lista):
    cont = 1
    for item in lista:
        print(cont, "-", item)
        cont += 1
    print("="*30)
