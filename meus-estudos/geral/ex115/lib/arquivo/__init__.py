def arquivoExiste(txt):
    try:
        a = open(txt, "rt")
        a.close()
    except FileNotFoundError:
        return False
    else: 
        return True