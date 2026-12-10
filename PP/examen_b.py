def evaluar_postfija(expresion: str) -> int:
    pila = []
    i = 0
    exp = expresion.split()
    while i < len(exp):
        token = exp[i]
        match token:
            case "+":
                op1 = pila.pop()
                op2 = pila.pop()
                res = op1 + op2
                pila.append(res)
            case "-":
                op1 = pila.pop()
                op2 = pila.pop()
                res = op1 - op2
                pila.append(res)
            case "*":
                op1 = pila.pop()
                op2 = pila.pop()
                res = op1 * op2
                pila.append(res)
            case _:
                pila.append(int(token))
                
        i += 1
    return pila.pop()