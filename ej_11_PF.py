cadena = "Dábale arroz a la zorra el abad"

quitaTildes = str.maketrans("áéíóú", "aeiou")

cadenaReversa = cadena[::-1]

cadenaLimpia = lambda s: s.translate(quitaTildes).lower().replace(" ", "")

esPalindromo = cadenaLimpia(cadena) == cadenaLimpia(cadenaReversa)