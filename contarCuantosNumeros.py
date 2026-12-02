contador = lambda n: 1 if n < 10 else 1 + contador(n//10)

res = contador(55)