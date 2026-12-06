import math


def get_find_pq(n: int, fi_n: int) -> str:
    S = n - fi_n + 1
    D = S * S - 4 * n
    sqrt_D = math.isqrt(D)
    p = (S + sqrt_D) // 2
    q = (S - sqrt_D) // 2

    return "\n".join([
        "Дано:",
        f"n = p * q = {n}",
        f"φ(n) = (p - 1)(q - 1) = {fi_n}",
        "",
        "1. Выразим сумму корней S = p + q из формулы функции Эйлера:",
        "φ(n) = pq - (p + q) + 1 = n - S + 1",
        f"S = n - φ(n) + 1 = {n} - {fi_n} + 1 = {S}",
        "",
        "2. Составим квадратное уравнение по теореме Виета (x² - Sx + n = 0):",
        f"x² - {S}x + {n} = 0",
        "",
        "3. Найдём дискриминант и корни:",
        f"D = S² - 4n = {S}² - 4 * {n} = {D}",
        f"√D = {sqrt_D}",
        f"p = (S + √D) / 2 = ({S} + {sqrt_D}) / 2 = {p}",
        f"q = (S - √D) / 2 = ({S} - {sqrt_D}) / 2 = {q}",
        "",
        f"Ответ: p = {p}, q = {q}"
    ])


# print(find_pq(10846805903, 10846597608))
