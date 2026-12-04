def ordenar_burbuja(lista: list[int]) -> list[int]:
    hubo_intercambio = True

    while hubo_intercambio:
        hubo_intercambio = False
        i = 0
        while i < (len(lista) - 1):
            if lista[i] > lista[i + 1]:
                lista[i], lista[i + 1] = lista[i + 1], lista[i]
                hubo_intercambio = True
            i += 1

    return lista

print(ordenar_burbuja([5,2,3,1, 6, 8, 7,4]))