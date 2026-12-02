ultimoCaracter = lambda s: s if len(s) == 1 else ultimoCaracter(s[1:])

res = ultimoCaracter("hola")