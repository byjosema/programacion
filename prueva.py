def es_consecutiva(secuencias: list[int]) -> bool:
    i = 1
    while i < len(secuencias):
        if secuencias[i] != secuencias[i - 1] +1:
            return False
        i += 1
    return True
print(es_consecutiva([1,2,3,4]))
print(es_consecutiva([1,2,4]))