elem = lambda e, t: False if t == () else True if e == t[0] \
                    else elem(e, t[1:])

r = elem("e", ("a", "b", "c", "d"))