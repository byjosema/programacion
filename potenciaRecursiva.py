potencia = lambda a, b: 1 if b == 0 else a * potencia(a, b-1)

potencia(2, 3)