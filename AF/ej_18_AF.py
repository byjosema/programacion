aux = lambda a, b: () if a == b else (b,)

quita = lambda e, t: () if t == () else \
aux(e, t[0]) + quita(e, t[1:])

r = quita("c", ("a", "b", "c"))