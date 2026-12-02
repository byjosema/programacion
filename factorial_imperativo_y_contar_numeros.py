def fact(n):
    res = 1
    while n > 1:
        res *= n
        n -= 1
    print(res)
fact(5)
"""
Si no se cumple que n >= 0 levantar una excepcion
valueerror (se usa raise)
"""

def contar_numeros(lista: list[int]) -> tuple[int, int, int]:
    pos = 0
    neg = 0
    cero = 0
    i = 0
    while i < len(lista):
        lista[i]
        if lista[i] > 0:
            pos += 1
        elif lista[i] < 0:
            neg += 1
        else:
            cero += 1
        
        i += 1
    return (pos,neg,cero)

"""
Crear una funcion que se llame eliminar_repetidos
tiene que devolver otra lista sin los elementos repetidos,
es decir si hay tres 2, que solo salga un 2: [1,2,3,2,5,2] -> [1,2,3,5]
"""