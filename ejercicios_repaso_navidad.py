"""
Escribir un programa que nos indique si podemos salir a la calle. Existen aspectos que
influirán en esta decisión: si está lloviendo y si hemos terminado nuestras tareas. Solo
podremos salir a la calle si no está lloviendo y hemos finalizado nuestras tareas. Existe
una opción en la que, indistintamente de lo anterior, podremos salir a la calle: el hecho
de que tengamos que ir a la biblioteca (para realizar algún trabajo, entregar un libro, etc.).
Preguntar al usuario si llueve, si ha finalizado las tareas y si necesita ir a la biblioteca. El
programa deberá mostrar (mediante un mensaje Sí o No) si es posible que se le otorgue
permiso para ir a la calle.

"""
def salir_a_la_calle() -> None:
    """
    Esta función sirve para determinar si podemos salir a la calle dependiendo de si
    hemos hecho los deberes y si está lloviendo.
    Exceptualmente podremos salir si necesitamos ir a la biblioteca.
    Podremos salir a la calle si hemos terminado los deberes y no llueve.
    
    
    
    Returns:
        return "Sí" or return "No"
    """
    esta_lloviendo = input("¿Está lloviendo? S/N: ")
    deberes_hechos = input("¿Has terminado los deberes? S/N: ")
    necesita_biblioteca = input("¿Necesitas salir a la biblioteca? S/N: ")
    
    
    if necesita_biblioteca == "S":
        print("Sí")
    elif esta_lloviendo == "N" and deberes_hechos == "S":
        print("Sí")
    else:
        print("No")















"""
Un frutero necesita calcular los beneficios anuales que obtiene de la venta de manzanas
y peras. Por este motivo, es necesario diseñar un programa que solicite las ventas (en
kilos) de cada semestre para cada fruta. El programa mostrará el importe total sabiendo
que el precio del kilo de manzanas está fijado en 2.35 € y el kilo de peras en 1.95 €.
"""
def beneficios_fruteria(kg_manzanas_1_sem: int, kg_manzanas_2_sem: int,kg_peras_1_sem: int, kg_peras_2_sem: int) -> float:
    """
    Esta funcion calcula el beneficio total de la venta de kg de manzanas y de peras
    
    Args:
    
    Returns:
        return ((kg_manzanas_1_sem + kg_manzanas_2_sem) * 2.35) + ((kg_peras_1_sem + kg_peras_2_sem) * 1.95)
    """
    return ((kg_manzanas_1_sem + kg_manzanas_2_sem) * 2.35) + ((kg_peras_1_sem + kg_peras_2_sem) * 1.95)














"""
Escribe un programa que pida un número al usuario y muestre su valor absoluto.
"""
def absoluto() -> None:
    n = float(input("Introduzca un número: "))
    print("El valor absoluto de", n, "es", abs(n))
    
    
    
    
    
    
    







"""
Escribe un programa que solicite las notas del primer, segundo y tercer trimestre (notas
enteras que se solicitarán al usuario). El programa debe mostrar la nota media del curso
como se utiliza en el boletín de calificaciones (sólo la parte entera) y como se usa en el
expediente académico (con decimales).
"""

def nota_curso() -> None:
    i = 0
    notas = []
    while i < 3:
        notas_usuario = int(input("Introduce las notas de cada trimestre: "))
        notas.append(notas_usuario)
        i += 1
    notas_sum = sum(notas)
    nota_boletin = round(notas_sum / 3)
    nota_exp = notas_sum / 3
    print(nota_boletin, nota_exp)












"""
Escribir un programa que pida como entrada un número decimal y lo muestre redondeado al entero más próximo.
"""
n = float(input("Introduce un numero: "))
print(round(n))