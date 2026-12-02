def cuadrado(n: int) -> None:
    i = 0
    while i < n:
        print("*" * n)
        i +=1
        

def linea(n: int) -> None:
    i = 1
    while i <= n:
        print(" " * i, "*", sep="")
        
        i += 1
        
        
def arbol(n: int) -> None:
    if n == 0:
        return
    anchura = 2 * n - 1
    i = 1
    while i < n:
       cant_ast = 2 * i - 1
       print(("*" * cant_ast).center(anchura))
       i += 1
       
    print("*".center(anchura))
    
    