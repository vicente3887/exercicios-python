from lib.interface import *
from time import sleep
from lib.arquivo import *
from pathlib import Path

arquivo = Path(__file__).parent / "listaNomes.txt"

if arquivoExiste(arquivo):
    print("O arquivo existe")
else:
    print("O arquivo não existe")

while True:
    cabeçalho("MENU")
    menu(["Adicionar", "Ver cadastrados","Listar pessoas", "Fechar programa"])
    res = int(input("Sua resposta:"))
    if res == 4:
        cabeçalho("OPÇÃO 4")
        print("Encerrando o programa!")
        break
    elif res == 1:
        cabeçalho("OPÇÃO 1")
    elif res == 2:
        cabeçalho("OPÇÃO 2")
    elif res == 3:
        cabeçalho("OPÇÃO 3")
    else:
        cabeçalho("DIGITE UMA OPÇÃO VALIDA!")
        sleep(2)