"""
Escribir en Python una función pura llamada max_ceros_consecutivos con la siguiente
signatura:
max_ceros_consecutivos(lista: list[int]) -> int
que reciba una lista de números enteros y devuelva la longitud máxima de una secuencia
contigua de ceros (0) dentro de la lista. Si no hay ningún cero o la lista está vacía,
devolverá 0.
"""

def max_ceros_consecutivos(lista: list[int]) -> int:
    """
    Esta funcion nos dice cuantos ceros consecutivos hay dentro de una secuencia.
    
    Args:
        lista[list[int]]: Lista que contiene la secuencia a analizar.
        
    Returns:
       0: si la lista no contiene ningun 0 o si está vacia.
       
    """
def max_ceros_consecutivos(lista: list[int]) -> int:
    i = 0
    racha_actual = 0
    racha_max = 0

    while i < len(lista):
        if lista[i] == 0:
            racha_actual += 1
            if racha_actual > racha_max:
                racha_max = racha_actual
        else:
            racha_actual = 0
        i += 1

    return racha_max















"""
Escribir en Python una función pura llamada segundo_mayor con la siguiente signatura:
segundo_mayor(numeros: list[int]) -> int | None
que reciba una lista de enteros y devuelva el segundo valor más grande (estrictamente
menor que el máximo absoluto). Si todos los elementos son iguales o la lista tiene menos
de 2 elementos, devolverá None.
1
>>> segundo_mayor([4, 9, 2, 9, 7, 5])
7
>>> segundo_mayor([5, 5, 5])
None
"""

def segundo_mayor(numeros: list[int]) -> int | None:
    if len(lista) < 2:
        return None
    
    aux = 0
    mayor = 0
    i = 0
    while i < len(lista):
        aux = lista[i]
        
        i += 1