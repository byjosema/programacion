repite = lambda s, n: "" if n == 0 else s + repite(s, n - 1)

s = repite("hola", 3)