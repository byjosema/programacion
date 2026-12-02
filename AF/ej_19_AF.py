aux = lambda a, b, t: (b,) if a == t else (t,)

sustituye = lambda a, b, t: () if t == () else aux(a, b, t[0]) + sustituye(a,b,t[1:])

