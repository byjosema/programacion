def ahorcado(intento: str) -> None:
    solucion = "INFORMATICA"
    i = 0
    res = ""
    if solucion == intento:
        print("¡Enhorabuena!")
    while i < len(solucion):
        if solucion[i]  in intento:
            res += solucion[i]
        else:
            res += "_"
        i += 1
    print(res)
ahorcado("MATEMATICAS")