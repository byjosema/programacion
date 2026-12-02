cadena = "¡Ramón! ¡Cuánto tiempo! ¿Cómo estás?"

quitaTildes = str.maketrans("áéíóú", "aeiou")

cadenaSinTildes = cadena.translate(quitaTildes)