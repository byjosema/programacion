par = lambda n: True if n == 0 else False if n == 1 else par(n-2) \
                if n >= 1 else par(n + 2)
                        
r = par(-50)