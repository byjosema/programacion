def calcular_nota_final(peso_examen, *notas_practicas, penalizacion = 0) -> float:
    """
    Calcula la nota final a partir de notas de practica y examen.
    
    >>> calcular_nota_final(0.5, 2.0, 4.0, 9.0)
    6.0
    """
    
    if len(notas_practicas) < 2:
        raise ValueError("Faltan notas para calcular")
    nota_examen = peso_examen * notas_practicas[-1]
    nota_practicas = 0
    i = 0
    while i < (len(notas_practicas) - 1):
        peso_practicas = (1 - peso_examen)/(len(notas_practicas) - 1)
        nota_practicas += notas_practicas[i] * peso_practicas
        i += 1
    return round(nota_practicas + nota_examen - penalizacion, 2)