def disparar(tablero: list[list[str]], fila: int, columna: int) -> None:
    try:
        celda = tablero[fila][columna]
        match celda:
            case "B":
                tablero[fila][columna] = "X"
                print("Tocado")
            case "~":
                tablero[fila][columna] = "0"
                print("Agua")
            case _:
                print("Ya disparaste aqui")
    except IndexError:
        print("Coordenada incorrecta")
    
def test_disparar(capsys):
    t = [["~", "B", "~", "~"],
         ["~", "B", "~", "B"],
         ["~", "0", "~", "X"],
         ["0", "~", "~", "~"]]
    disparar(t, 1, 3)
    captura = capsys.readouterr()
    assert captura.out == "Tocado\n"
    assert t[1][3] == "X"