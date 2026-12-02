parPositivo = lambda n: True if n == 0 else False if n == 1 else parPositivo(n-2)
                        
r = parPositivo(51)