ant = lambda n: n-1
sig = lambda n: n+1

suma_lenta = lambda a, b: b if a == 0 else suma_lenta(ant(a), sig(b))

res = suma_lenta(5,5)