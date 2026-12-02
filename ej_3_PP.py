def hallar_1(n, k):
    def fact(num):
        res = 1
        while num > 1:
            res *= num
            num -= 1
        return res
    
    numerador = fact(n)
    denominador = fact(n - k) * fact(k)
    
    return numerador // denominador
        
        
def hallar_2(n, k):
    def fact(num):
        res = 1
        while num > 1:
            res *= num
            num -= 1
        return res

    numerador = 1
    actual = n
    while actual > k:
        numerador *= actual
        actual -= 1

    denominador = fact(n - k)
    return numerador // denominador