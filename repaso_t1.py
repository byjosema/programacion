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
    """
    Devuelve el segundo valor distinto más grande de una lista.

    Args:
        numeros: Lista de enteros a analizar.

    Returns:
        El mayor valor estrictamente menor que el máximo, o None si
        hay menos de 2 elementos o todos son iguales.
    """
    mayor = None
    seg_mayor = None
    i = 0

    while i < len(numeros):
        if mayor is None or numeros[i] > mayor:
            seg_mayor = mayor
            mayor = numeros[i]
        elif numeros[i] < mayor and (seg_mayor is None or numeros[i] > seg_mayor):
            seg_mayor = numeros[i]
        i += 1

    return seg_mayor












"""
Escribir en Python una función pura llamada comprimir_cadena con la siguiente signatura:
comprimir_cadena(texto: str) -> str
que reciba una cadena de caracteres y la devuelva comprimida indicando cada carácter
seguido del número de veces consecutivas que aparece. Si el carácter aparece una sola
vez, también se incluirá el 1.
>>> comprimir_cadena("aaabbcdddda")
'a3b2c1d4a1'
>>> comprimir_cadena("")
''
"""

def comprimir_cadena(texto: str) -> str:
    """
    Comprime una cadena indicando cada carácter y sus repeticiones seguidas.

    Args:
        texto: Cadena a comprimir.

    Returns:
        Cada carácter seguido del número de veces consecutivas que
        aparece, o una cadena vacía si el texto está vacío.
    """
    caracteres = list(texto)
    resultado = ""
    contador = 1
    i = 0

    while i < len(caracteres):
        if i + 1 < len(caracteres) and caracteres[i] == caracteres[i + 1]:
            contador += 1
        else:
            resultado += caracteres[i] + str(contador)
            contador = 1
        i += 1

    return resultado