import random
import math


def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y


def mod_inverse(a, m):
    gcd, x, y = extended_gcd(a, m)
    if gcd != 1:
        raise ValueError("Обратного элемента не существует")
    return x % m


def solve_elgamal(p, g, y, u=None, v=None, message=None, k=None):
    output = []

    output.append("=== ШИФР ЭЛЬ-ГАМАЛЯ ===")
    output.append(f"Открытый ключ: p={p}, g={g}, y={y}")
    output.append("")

    # ------------------------------------------------------------
    # Шаг 1. Нахождение секретного ключа x
    # ------------------------------------------------------------
    output.append("--- Шаг 1: Нахождение секретного ключа x ---")
    output.append(f"Ищем x, такой что g^x ≡ y (mod p): {g}^x ≡ {y} (mod {p})")

    current = 1
    x = None

    for exp in range(1, p):
        previous = current
        current = (current * g) % p
        output.append(
            f"  x={exp}: {previous} * {g} mod {p} = {current}"
        )

        if current == y:
            x = exp
            output.append(
                f"  Совпадение найдено: {g}^{x} ≡ {y} (mod {p})"
            )
            break

    if x is None:
        raise ValueError("Секретный ключ не найден")

    output.append(f"=> Секретный ключ x = {x}")
    output.append("")

    # ------------------------------------------------------------
    # Шаг 2. Расшифрование шифртекста (u, v)
    # ------------------------------------------------------------
    if u is not None and v is not None:
        output.append("--- Шаг 2: Расшифрование шифртекста ---")
        output.append(f"Шифртекст: (u, v) = ({u}, {v})")
        output.append(f"Используем секретный ключ x = {x}")

        output.append(
            f"Вычисляем общий секрет: s = u^x mod p = "
            f"{u}^{x} mod {p}"
        )
        s = pow(u, x, p)
        output.append(f"  s = {s}")

        output.append(
            f"Находим обратный элемент к s по модулю {p}: "
            f"s^(-1) mod {p}"
        )
        s_inv = mod_inverse(s, p)
        output.append(f"  s^(-1) = {s_inv}")
        output.append(
            f"  Проверка: {s} * {s_inv} mod {p} = "
            f"{(s * s_inv) % p}"
        )

        output.append(
            f"Вычисляем открытый текст: "
            f"m = v * s^(-1) mod p"
        )
        m = (v * s_inv) % p
        output.append(
            f"  m = {v} * {s_inv} mod {p} = {m}"
        )

        output.append(f"=> Открытый текст m = {m}")
        output.append("")

    # ------------------------------------------------------------
    # Шаг 3. Шифрование сообщения
    # ------------------------------------------------------------
    if message is not None:
        output.append("--- Шаг 3: Шифрование сообщения ---")
        output.append(f"Сообщение m = {message}")

        if k is None:
            k = random.randint(1, p - 2)
            while math.gcd(k, p - 1) != 1:
                k = random.randint(1, p - 2)
            output.append(f"Случайно выбрано k = {k}")
        else:
            output.append(f"Используется k = {k}")

        u_enc = pow(g, k, p)
        output.append(
            f"u = g^k mod p = {g}^{k} mod {p} = {u_enc}"
        )

        yk = pow(y, k, p)
        output.append(
            f"y^k mod p = {y}^{k} mod {p} = {yk}"
        )

        v_enc = (message * yk) % p
        output.append(
            f"v = m * y^k mod p = "
            f"{message} * {yk} mod {p} = {v_enc}"
        )

        output.append(f"=> Шифртекст: ({u_enc}, {v_enc})")
        output.append("")

    output.append("-" * 45)
    return "\n".join(output)


# ==================== ПРИМЕР ====================
if __name__ == "__main__":
    print(solve_elgamal(
        p=53,
        g=2,
        y=7,
        u=9,
        v=7,
        message=21,
        k=5
    ))
