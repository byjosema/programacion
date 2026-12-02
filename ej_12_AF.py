sumaDigitos = lambda n: n if n < 10 else n % 10 + sumaDigitos(n // 10)

r=sumaDigitos(123)