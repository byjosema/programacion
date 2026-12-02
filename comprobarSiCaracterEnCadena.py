esta = lambda s, c: False if s == "" else s[0] == c or esta(s[1:], c) 

res = esta("hola", "x")