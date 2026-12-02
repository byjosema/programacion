invertir=  lambda s: "" if s == "" else invertir(s[1:]) + s[0]

res = invertir("hola")