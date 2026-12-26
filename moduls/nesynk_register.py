def poly_to_str(binary_str: str) -> str:
    binary_str = binary_str.lstrip("0") or "0"
    if binary_str == "0":
        return "0"
    terms = []
    length = len(binary_str)
    for i, bit in enumerate(binary_str):
        if bit == "1":
            power = length - i - 1
            if power == 0:
                terms.append("1")
            elif power == 1:
                terms.append("x")
            else:
                terms.append(f"x^{power}")
    return " + ".join(terms)


def poly_divmod_gf2(a: str, b: str, verbose: bool = False):
    a = a.lstrip("0") or "0"
    b = b.lstrip("0") or "0"
    if b == "0":
        raise ZeroDivisionError("Делитель не может быть нулевым.")
    log = []
    if a == "0" or len(a) < len(b):
        return "0", a, log

    deg_a = len(a) - 1
    deg_b = len(b) - 1
    quot = ["0"] * (deg_a - deg_b + 1)
    rem = a
    step = 1

    while rem != "0" and len(rem) >= len(b):
        shift = len(rem) - len(b)
        idx = (deg_a - deg_b) - shift
        quot[idx] = "1"

        shifted_b = b + "0" * shift
        shifted_b_padded = shifted_b.zfill(len(rem))
        xor_res = bin(int(rem, 2) ^ int(shifted_b_padded, 2))[
            2:].zfill(len(rem))
        new_rem = xor_res.lstrip("0") or "0"

        if verbose:
            log.append(
                f"  Шаг {step}: {poly_to_str(rem)} ⊕ {poly_to_str(shifted_b)} "
                f"= {poly_to_str(new_rem)}"
            )
        rem = new_rem
        step += 1

    return "".join(quot).lstrip("0") or "0", rem, log


def generate_irreducible_polys(max_deg: int) -> list:
    irreducibles = []
    if max_deg >= 1:
        irreducibles.extend(["10", "11"])
    for d in range(2, max_deg + 1):
        for mid in range(1 << (d - 1)):
            candidate = "1" + bin(mid)[2:].zfill(d - 1) + "1"
            is_irred = True
            for p in irreducibles:
                if len(p) - 1 > d // 2:
                    break
                _, r, _ = poly_divmod_gf2(candidate, p)
                if r == "0":
                    is_irred = False
                    break
            if is_irred:
                irreducibles.append(candidate)
    return irreducibles


def prime_divisors(n: int) -> list:
    divs = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            divs.add(d)
            n //= d
        d += 1
    if n > 1:
        divs.add(n)
    return sorted(divs)


def format_division_block(a: str, b: str, q: str, r: str,
                          indent: str = "  ",
                          extra_result: str = "") -> list:
    """
    Возвращает список строк с явными полями:
    Числитель, Знаменатель, Остаток, Результат.
    В 'Результат' пишется 'делится нацело' / 'не делится',
    плюс частное в скобках и (опционально) комментарий extra_result.
    """
    if r == "0":
        res_word = "делится нацело"
    else:
        res_word = "не делится"

    result_line = f"{res_word}  [частное = {q} ({poly_to_str(q)})]"
    if extra_result:
        result_line += f"  {extra_result}"

    return [
        f"{indent}Числитель:    {a}  ({poly_to_str(a)})",
        f"{indent}Знаменатель:  {b}  ({poly_to_str(b)})",
        f"{indent}Остаток:      {r}  ({poly_to_str(r)})",
        f"{indent}Результат:    {result_line}",
    ]


def solve_primitivity_analysis(a: str, verbose: bool = False):
    a = a.strip()
    if not a or any(ch not in "01" for ch in a):
        return "Ошибка: введите корректную двоичную строку.", False

    a = a.lstrip("0") or "0"
    n = len(a) - 1
    if n < 1:
        return "Ошибка: степень многочлена должна быть >= 1.", False

    output = [
        "=== ПРОВЕРКА МНОГОЧЛЕНА НА ПРИМИТИВНОСТЬ ===",
        f"Многочлен: {a}  =>  {poly_to_str(a)}",
        f"Степень: {n}",
        ""
    ]

    if n == 1:
        output.append(
            "Многочлены степени 1 не рассматриваются как примитивные.")
        output.append("Вердикт: НЕ ПРИМИТИВНЫЙ")
        output.append("Примитивным не является.")
        return "\n".join(output), False

    # --- Шаг 1: проверка приводимости ---
    output.append("--- Шаг 1: проверка приводимости ---")

    # Быстрая проверка делимости на x (свободный член = 0)
    if a[-1] == "0":
        q, r, _ = poly_divmod_gf2(a, "10")
        output.append("Минимальное доказательство приводимости (1 делитель):")
        output.extend(format_division_block(a, "10", q, r))
        output.append(
            f"  Разложение: {poly_to_str(a)} = "
            f"({poly_to_str('10')}) * ({poly_to_str(q)})"
        )
        output.append("")
        output.append("Примитивный многочлен обязан быть неприводимым.")
        output.append("Так как многочлен приводим — он НЕ ПРИМИТИВНЫЙ.")
        output.append("")
        output.append("Вердикт: НЕ ПРИМИТИВНЫЙ (причина: приводим)")
        output.append("Примитивным не является.")
        return "\n".join(output), False

    max_deg = n // 2
    irreducibles = generate_irreducible_polys(max_deg)

    divisions_log = []
    witness = None

    for p in irreducibles:
        q, r, log = poly_divmod_gf2(a, p, verbose=verbose)
        if r == "0":
            witness = (p, q, r, log)
            break
        else:
            divisions_log.append((p, q, r, log))

    if witness is not None:
        # ПРИВОДИМ -> только один пример
        p, q, r, log = witness
        output.append("Минимальное доказательство приводимости (1 делитель):")
        output.extend(format_division_block(a, p, q, r))
        output.append(
            f"  Разложение: {poly_to_str(a)} = "
            f"({poly_to_str(p)}) * ({poly_to_str(q)})"
        )
        if verbose and log:
            output.append("")
            output.append("Пошаговое деление:")
            output.extend(log)
        output.append("")
        output.append("Примитивный многочлен обязан быть неприводимым.")
        output.append("Так как многочлен приводим — он НЕ ПРИМИТИВНЫЙ.")
        output.append("")
        output.append("Вердикт: НЕ ПРИМИТИВНЫЙ (причина: приводим)")
        output.append("Примитивным не является.")
        return "\n".join(output), False

    # НЕПРИВОДИМ -> полный вывод всех делений
    output.append(
        f"Критерий: если многочлен степени {n} приводим, у него есть "
        f"неприводимый делитель степени <= {max_deg}."
    )
    output.append(
        f"Проверяем все неприводимые многочлены степеней 1..{max_deg} "
        f"({len(irreducibles)} шт.):"
    )
    output.append("")

    for i, (p, q, r, log) in enumerate(divisions_log, start=1):
        output.append(f"{i}) Проверка делителя {p} ({poly_to_str(p)}):")
        output.extend(format_division_block(a, p, q, r, indent="   "))
        if verbose and log:
            output.append("   Пошаговое деление:")
            for line in log:
                output.append("   " + line)
        output.append("")

    output.append("--- Итог проверки неприводимости ---")
    output.append(
        f"Ни для одного неприводимого многочлена степени <= {max_deg} "
        f"остаток не равен 0."
    )
    output.append("Следовательно, многочлен НЕПРИВОДИМ.")
    output.append("")

    # --- Шаг 2: проверка примитивности ---
    output.append("--- Шаг 2: проверка примитивности ---")
    max_period = 2 ** n - 1
    primes = prime_divisors(max_period)

    output.append(f"Максимальный период: 2^{n} - 1 = {max_period}")
    output.append(f"Простые делители {max_period}: {primes}")
    output.append("")
    output.append("Критерий примитивности (для неприводимого f степени n):")
    output.append(f"Для каждого простого p | {max_period}:")
    output.append(f"f(x) НЕ должно делить x^( {max_period} / p ) + 1.")
    output.append("")

    for p in primes:
        d = max_period // p
        target = "1" + "0" * (d - 1) + "1"
        q, r, log = poly_divmod_gf2(target, a, verbose=verbose)

        output.append(
            f"Простой делитель p = {p} (d = {max_period} / {p} = {d}):")

        extra = ""
        if r == "0":
            extra = f"-> период <= {d} < {max_period}"

        output.extend(format_division_block(target, a, q, r,
                                            indent="  ",
                                            extra_result=extra))
        if verbose and log:
            output.append("  Пошаговое деление:")
            for line in log:
                output.append("  " + line)

        if r == "0":
            output.append("")
            output.append("Вердикт: НЕ ПРИМИТИВНЫЙ")
            output.append(f"Причина: f(x) делит x^{d} + 1 (период <= {d}).")
            output.append("Примитивным не является.")
            return "\n".join(output), False
        output.append("")

    output.append("Все простые делители проверены:")
    output.append(
        f"f(x) не делит x^({max_period}/p) + 1 ни для одного простого p."
    )
    output.append("")
    output.append("Вердикт: ПРИМИТИВНЫЙ")
    output.append(f"Период последовательности = {max_period}.")
    return "\n".join(output), True


def solve_primitivity_batch(polys: list, verbose: bool = False) -> str:
    outputs = []
    primitives = []

    for i, poly in enumerate(polys, start=1):
        report, is_prim = solve_primitivity_analysis(poly, verbose=verbose)
        outputs.append(f"===== Многочлен #{i}: {poly} =====")
        outputs.append(report)
        outputs.append("")
        if is_prim:
            primitives.append(poly)

    outputs.append("=" * 60)
    outputs.append("ИТОГ ПО ВСЕМУ СПИСКУ:")

    if primitives:
        outputs.append(f"Примитивные многочлены: {primitives}")
        outputs.append(
            f"Количество примитивных: {len(primitives)} из {len(polys)}."
        )
    else:
        outputs.append("Примитивных многочленов среди данных НЕТ.")
        outputs.append(
            "(Ни один из проверенных многочленов не является примитивным.)"
        )

    return "\n".join(outputs)


if __name__ == "__main__":
    polys = ["1110101", "1010001", "1100001"]
    print(solve_primitivity_batch(polys, verbose=False))
