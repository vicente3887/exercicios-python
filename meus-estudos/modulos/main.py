import moeda

n = float(input("Digite um valor: "))

print("#"*30)
print(f"O dobro de {n} é {moeda.moeda(moeda.dobro(n))}" )
print(f"A metade de {n} é {moeda.moeda(moeda.metade(n))}" )
print(f"O aumento de {n} é {moeda.moeda(moeda.aumentar(n))}" )
print(f"A diminuição de {n} é {moeda.moeda(moeda.diminuir(n))}" )

