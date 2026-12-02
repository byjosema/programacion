long = lambda s: 0 if s == "" else 1 + long(s[1:])

res = long("buenas")