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
def redondeo():
    n = float(input("Introduce un numero: "))
    print(round(n))















"""
Un economista te ha encargado un programa para realizar cálculos con el IVA. El
programa debe solicitar la base imponible y el IVA que se debe aplicar. Muestra en
pantalla el importe correspondiente al IVA y al total.
"""
def calculos_iva(base_imponible: float, iva: int) -> None:
    """
    La funcion sirve para saber cuanto va a perder después de aplicar el
    iva
    
    Args:
        base_imponible(float):  Es el valor inicial del producto
        iva(int): Es el impuesto que le vamos a aplicar a la base imponible
        
    Returns:
        print(cant_iva, cant_total)
    """
    cant_iva = base_imponible * (iva / 100)
    cant_total = base_imponible - cant_iva
    print(cant_iva, cant_total)
    
    
    
    
    
    
    
    
    
    
"""
Escribe un programa que tome como entrada un número entero e indique qué cantidad
hay que sumarle para que el resultado sea múltiplo de 7. Un ejemplo:
A 2 hay que sumarle 5 para que el resultado (2 + 5 = 7) sea múltiplo de
7.
A 13 hay que sumarle 1 para que el resultado (13 + 1 = 14) sea múltiplo de 7.
"""
def mult_siete(num: int) -> int:
    """
    Este programa recibe un numero y nos dice cuanto hay que sumarle a dicho numero
    para ser multiplo de 7
    
    Args:
        num(int): El numero que debemos saber si es multiplo de 7 y cuanto le queda
    
    Returns:
        return cont
    """
    aux = True
    cont = 0
    while aux == True:
        if num % 7 == 0:
            return cont
        cont += 1
        num += 1
print(mult_siete(2))












"""
Modifica el ejercicio anterior para que, indicando dos números n y m, diga qué cantidad
hay que sumarle a n para que sea múltiplo de m.
"""
def mult_m(n: int, m: int) -> int:
    """
     Este programa recibe un numero y nos dice cuanto hay que sumarle a dicho numero
    para ser multiplo de 7
    
    Args:
        n(int): El numero que debemos saber si es multiplo de m y cuanto le queda para serlo.
        m(int): Es el numero que queremos comprobar si el otro es multiplo
    
    Returns:
        return cont
    """
    aux = True
    cont = 0
    while aux == True:
        if n % m == 0:
            return cont
        cont += 1
        n += 1