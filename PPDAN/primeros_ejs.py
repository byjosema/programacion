from typing import Iterator, Iterable
from functools import reduce
from operator import add
#ej 1
precios = [10.00, 25.50, 14.99, 88.00]
precios_iva_incluido = list(map(lambda x: round(x * 0.21 + x, 2), precios))
print(precios_iva_incluido)



#ej 2
precios = [10.00, 25.50, 14.99, 88.00]
descuento = [0.10, 0.25, 0.50, 0.30]

def precios_con_descuento(precios: Iterable[float], descuento: Iterable[float]) -> list[float]:
    return list(map(lambda t: round(t[0] * (1 - t[1]), 2),zip(precios, descuento)))
    
    
    res = []
    i = 0
    while i < len(precios):
        res.append(round(precios[i] - precios[i] * descuento[i], 2))
        i += 1
    return res

#ej 3
notas = [("Antonio", 4), ("Maria", 9.4), ("Andres", 8.2), ("Paco", 8.2)]
def calificaciones(notas: Iterable[tuple[str, float]]) -> Iterator[float]:
    return map(lambda t: t[1], notas)



#ej 4
def aprobados(notas: Iterable[tuple[str, float]]) -> Iterator[tuple[str, float]]:
    return filter(lambda t: t[1] >= 4.5,notas)




#ej 5
def contador(flujo: Iterable) -> int:
    return reduce(lambda acc, _: acc + 1, flujo, 0) # el guio bajo es la var anonima, significa que hay una variable pero no la vamos a usar








#ej 6
def sumador(flujo: Iterable):
    return reduce(add, flujo, 0)






def media(flujo: Iterable[float]) -> float:
    return sumador(flujo) / contador(flujo)