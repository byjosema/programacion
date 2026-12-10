"""
Debe recibir una lista de tuplas de la forma (valor, cantidad)
y devuelve una nueva lista que contenga _cantidad_copias del
_valor_original
"""


from typing import Any

def colapsar(lista: list[tuple[Any, int]]) -> list[Any]:
    """
    >>> colapsar([(7, 3), (2, 1)])
    [7, 7, 7, 2]
    """
    
    
    i = 0
    nueva_lista = []
    while i < len(lista):
        elem, cant = lista[i]
        nueva_lista += [elem] * cant
        i += 1
    return nueva_lista

colapsar([(7, 3), (2, 1)])







def compresion_simple(lista: list[Any]) -> list[tuple[Any, int]]:
    """
    comprime los elementos repetidos de una lista de enteros
    
    
    devuelve una lista donde las repeticiones consecutivas son sustituidas
    por tuplas de la forma (valor, cantidad)
    
    >>> compresion_simple([1, 1, 1, 2, 2, 1, 3])
    [(1, 3), (2, 2), (1, 1), (3, 1)]
    
    >>> compresion_simple([])
    []
    """
    
    res = []
    i = 0
    while i < len(lista):
        elem, cant = lista[i], 0
        while i < len(lista) and lista[i] == elem:
            cant += 1
            i += 1

        res.append((elem, cant))
    return res


















def normalizar_nombres(nombres: list[str]) -> list[str]:
    """
    recibe una lista de cadenas con posibles espacios extra y que mezcla
    incorrectamente mayus y mins, y devuelve una lista con los nombres
    normalizados
    
    -quita espacios iniciales y finales
    -sustituye espacios consecutivos por 1 solo
    -Pone la inicial de cada palabra en mayus y el resto en mins



    >>> normalizar_nombres(["   Ana     López", "JOSE PÉREZ  "])
    (["Ana López","Jose Perez"])
    """
    
    def limpiar(nombre: str) -> str:
        return " ".join(nombre.split()).title()
    res = []    
    i = 0
    while i < len(nombres):
        res.append(limpiar(nombres[i]))
        i += 1
    return res












def intercalar(a: list, b: list) -> list:
    """
    Recibe dos listas y devuelve una nueva lista con los elementos
    intercalados
    
    >>> intercalar([1, 3, 5], [2, 4, 6])
    [1, 2, 3, 4, 5, 6]
    >>> intercalar([1, 3], [2, 4, 6, 8])
    [1, 2, 3, 4, 6, 8]
    """
    i = 0
    nueva_lista = []
    while i < len(a) or i < len(b):
        if i < len(a):
            nueva_lista.append(a[i])
        if i < len(b):
            nueva_lista.append(b[i])
        i += 1
    return nueva_lista























def analizar_secuencias(lista: list[list[int]]) -> list[tuple[int, int, int]]:
    """
    Recibe una lista de listas de num enteros, y para cada sublista, devuelva
    una tupla que contenga longitud suma y maximo.
    """
    i = 0
    nueva_lista = []
    tupla = ()
    while i < len(lista): 
        nueva_lista.append(len(lista[i]))
        nueva_lista.append(sum(lista[i]))
        nueva_lista.append(max(lista[i]))
        tupla = nueva_lista
        i += 1
    return tupla
























def evaluar_arbol(exp: list|int) -> int:
    if type(exp) == int:
        return exp
    op, op1, op2 = exp
    op1 = evaluar_arbol(op1)
    op2 = evaluar_arbol(op2)
    match op:
        case "+": return op1 + op2
        case "-": return op1 - op2
        case "*": return op1 * op2
        case _: raise ValueError("Operador incorrecto")
        
        
        
        
        
        
        
        
        
        
        
        
        
        



def simular_cola(operaciones: list[tuple[str, int]]) -> list[int]:
    nueva_lista = []
    i = 0
    while i < len(operaciones):
        opc = operaciones[i][0]
        match opc:
            case "encolar": nueva_lista.append(operaciones[i][1])
            case "desencolar":
                if len(nueva_lista) > 0:
                    del nueva_lista[0]
        i += 1
    return nueva_lista











"""

def suma2(lista: list[int], total:int) -> list[int]:
    i = 0
    while i < len(lista):
        j = i + 1
        while j < len(lista):
            if lista[i] + lista[j] == total:
                return [lista[i], lista[j]]
            j +=1
        i += 1
    return []
        
"""

def suma2(lista: list[int], total:int) -> list[int]:
    i = 0
    while i < len(lista):
        if total - lista[i] in lista[i + 1:]:
            return [lista[i], total - lista[i]]
        i += 1
    return []














def cuadrado(n:int) ->list[list[int]]:
    fila = list(range(1, n + 1))
    res = [fila]
    i = 2
    while i <= n:
        fila = fila[-1:] + fila[:-1]
        res.append(fila)
        i +=1
    return res













"""
def es_consecutiva(secuencias: list[int]) -> bool:
    i = 1
    while i < len(secuencias):
        if secuencias[i - 1] + 1 != secuencias[i]:
            return False
        i += 1
    return True
"""

def es_consecutiva(lista: list[int]) -> bool:
    lista2 = list(range(lista[0], lista[-1] + 1))
    return lista == lista2















def interpretar_codigos(codigos: list[str]) -> list[int]:
    i, res = 0, []
    while i < len(codigos):
        op, num = codigos[i].split(":")
        num = int(num)
        match op:
            case "SUMA":
                num += 1
            case "RESTA":
                num -= 1
            case "DOBLE":
                num *= 2
        res.append(num)
        i +=1
    return res













def enteros_cubiertos(lista: list[tuple[int, int]]) -> int:
    i = 0
    nueva = []
    while i < len(lista):
        n1, n2 = lista[i]
<<<<<<< HEAD
        j = 0
        while j < len(range(n1, n2 + 1)):
            if n1 + j not in nueva:
                nueva.append(n1 + j)
            j += 1
=======
        while n1 <= n2:
            if n1 not in nueva:
                nueva.append(n1)
            n1 += 1
>>>>>>> f217f15 (4/12/2026)
        i += 1
    return len(nueva)

"""
print(enteros_cubiertos([(80, 81), (1, 2), (9, 11)]))
"""
"""
print(enteros_cubiertos([(3, 6), (4, 6), (5, 6)]))
<<<<<<< HEAD
"""
=======
"""















def particiones_crecientes(xs: list[int]) -> list[list[int]]:
    if xs == []:
        return []
    i = 1
    res = []
    elem = [xs[0]]
    while i < len(xs):
        if xs[i] > xs[i - 1]:
            elem.append(xs[i])
        else:
            res.append(elem)
            elem = [xs[i]]
        i += 1
    res.append(elem)
    return res
"""
print(particiones_crecientes([1,2,3,1,2,0,5]))
"""


















def ahorcado(intento: str) -> None:
    solucion = "INFORMATICA"
    i = 0
    res = ""
    if solucion == intento:
        print("¡Enhorabuena!")
    while i < len(solucion):
        if solucion[i]  in intento:
            print(solucion[i], end="")
        else:
             print("_", end="")
        i += 1
ahorcado("MATEMATICAS")
>>>>>>> f217f15 (4/12/2026)
