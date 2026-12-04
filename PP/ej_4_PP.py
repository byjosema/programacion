def eliminar_negativos(numeros: list[int]) -> None:
    i = 0
    j = 0
    eliminar = []
    while i < len(numeros):
        if numeros[i] < 0:
            eliminar.append(numeros[i])
        i +=1
    while j < len(eliminar):
        if eliminar[j] in numeros:
            numeros.remove(eliminar[j])
        j += 1
    return numeros
print(eliminar_negativos([1,2,-2,7,-3,-1, 5, -2, 8, -3]))