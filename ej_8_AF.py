valorFuncion = lambda n: 0 if n == 0 else 1 + 2 * valorFuncion(n - 1)

r = valorFuncion(3)