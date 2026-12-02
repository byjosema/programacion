"""
Crear una funcion que se llame eliminar_repetidos
tiene que devolver otra lista sin los elementos repetidos,
es decir si hay tres 2, que solo salga un 2: [1,2,3,2,5,2] -> [1,2,3,5]
"""

def eliminar_repetidos(lista: list) -> None:
    i = 0
    while i < len(lista):
        j = i + 1
        while j < len(lista):
            if lista[i] == lista[j]:
                del lista[j]
            else:
                j += 1
        i += 1
        
lista = [1,2,3,2,5,2]

eliminar_repetidos(lista)

print(lista)