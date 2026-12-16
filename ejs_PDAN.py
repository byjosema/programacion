"""
def f(l: list[int]) -> list[int]:
    res = []
    for e in l:
        res.append(e**3)
    return res
"""
def f(l: list[int], g) -> list[int]:
    res = []
    for e in l:
        res.append(g(e))
    return res



map(lambda x: x.upper(), 'abcde')

it = map(lambda l: len(l), [[1,2], [5,2,3], [9,4,6,2],[6]])