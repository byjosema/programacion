cuantos = lambda e, t: 0 if t == () else (1 if t[0] == e else 0) + cuantos(e,t[1:])

r = cuantos(5, (5, 2, 5, 2, 3 ,4 ,5))