def es_palindromo(lista: list) -> bool:
    if lista == []:
        return True
    if lista[0] != lista[-1]:
        return False
    return es_palindromo(lista[1:-1])
print(es_palindromo([1,2,1,1]))












def clasificar_notas(estudiantes: list[tuple[str, float]]) -> list[tuple[str, list[str]]]:
    susp, aprob, sob = [], [], []
    i = 0
    while i < len(estudiantes):
        nombre, nota = estudiantes[i]
        if nota < 5.0:
            susp.append(nombre)
        elif nota < 9.0:
            aprob.append(nombre)
        else:
            sob.append(nombre)
        i += 0
    return [("Susp", susp), ("Aprob", aprob), ("Sob", sob)]













def son_anagramas(palabra1: str, palabra2: str) -> bool:
    palabra1 = sorted(list("".join(palabra1.lower().split())))
    palabra2 = sorted(list("".join(palabra2.lower().split())))
    return palabra1 == palabra2












def es_triangular_superior(matriz: list[list[int]]) -> bool:
    i = 0
    while i < len(matriz):
        j = 0
        while j < len(matriz):
            if i == j:
                break
            if matriz[i][j] != 0:
                return False
            j += 1
        i += 1
    return True