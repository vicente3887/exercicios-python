def leiaInt(msg):
    x = False
    while True:
        n = str(input(msg))
        if n.isnumeric():
            valor=int(n)
            x = True
        else:
            print("ERRO! Digite um numero inteiro válido.")
        if x:
            break
    return valor

n = leiaInt("Digite um numero: ")
print(f"Voce digitou o numero {n}")
            
