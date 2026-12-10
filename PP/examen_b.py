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
                res = op2 - op1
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



















def mezclar_ordenada(list1: list[int], list2: list[int]) -> list[int]:
    if list1 == []:
        return list2[:]
    if lista2 == []:
        return list1[:]
    if list1[0] <= list2[0]:
        return [list1[0]] + mezclar_ordenadas(list1[1:], list2)
    return [list2[0]] + mezclar_ordenadas(list1, list2[1:])











def rotar(lista: list, k: int) -> list:
    if lista == []:
        return []
    res = lista[:]
    if k > 0:
        while k > 0:
            e = res.pop()
            res.insert(0, e)
            k -= 1
    else:
        while k < 0:
            e = res.pop(0)
            res.append(e)
            k += 1
    return res
        











def es_alternante(sec: list[int]) -> bool:
    if len(sec) <= 1:
        return True
    i = 0
    while i < len(sec) - 1:
        if secuencia[i] % secuencia[i + 1] % 2:
            return False
        i += 1
    return True