def es_cuadrada(matriz: list[list[int]]) -> bool:
    num_filas = len(matriz)
    i = 0
    while i < num_filas:
        num_columnas = len(matriz[i])
        if num_columnas != num_filas:
            return False
        i += 1
    return True

def analizar_diagonales(matriz: list[list[int]]) -> None | tuple[int, int]:
    if matriz == [] or not es_cuadrada(matriz):
         return None
        
    i = 0
    j = len(matriz) - 1
    suma_principal, suma_secundaria= 0, 0
    while i < len(matriz):
        suma_principal += matriz[i][i] 
        suma_secundaria += matriz[i][j]
        i += 1
        j -= 1
    return (suma_principal, suma_secundaria)

datos = [[4,8,3], [2,6,5], [1,9,7]]