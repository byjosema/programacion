def eliminar_duplicados_consecutivos(lista: list) -> None:
    i = 0
    while i < len(lista) - 1:
        if lista[i] == lista[i+1]:
            del lista[i + 1]
        else:
            i += 1
            
datos = [1, 1, 2, 2, 2, 3, 1, 1]