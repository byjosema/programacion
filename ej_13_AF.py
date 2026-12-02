volteaNumero = lambda n: n if n < 10 else str(n % 10) + str(volteaNumero(n // 10))

r = int(volteaNumero(153))