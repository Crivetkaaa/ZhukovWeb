from moduls.sp_block import solve_reverse

len_spliter = 40


def add_zero(a, true_len):
    if len(a) < true_len:
        zeros = true_len - len(a)
        a = "0" * zeros + a
    return a


def str_2_list(st: str) -> list:
    st = list(map(int, st.split(" ")))
    return st


def xor(a: str, b: str) -> str:
    return ''.join(
        map(str, [(int(i) + int(j)) % 2 for i, j in zip(a, b)])
    )


def solve_blocks_encryption(sb: str, pb: str, k1: str, k2: str, k3: str, p3: str):
    output = []

    sb = str_2_list(sb)
    pb = list(map(lambda x: x - 1, str_2_list(pb)))

    output.append("=" * len_spliter)
    output.append("ИСХОДНЫЕ ДАННЫЕ")
    output.append("=" * len_spliter)
    output.append(f"S-блок:     {sb}")
    output.append(f"P-блок: "
                  f"{[x + 1 for x in pb]}")
    output.append(f"k(1) = {k1}")
    output.append(f"k(2) = {k2}")
    output.append(f"k(3) = {k3}")
    output.append(f"p(3) = {p3}  (шифртекст)")
    output.append("")

    output.append("=" * len_spliter)
    output.append("ПОСТРОЕНИЕ ОБРАТНЫХ ПЕРЕСТАНОВОК")
    output.append("=" * len_spliter)
    solve_reverse(sb)
    solve_reverse(pb)
    output.append(f"Обратный S-блок: {sb}")
    output.append(f"Обратный P-блок: {list(map(lambda x: x + 1, pb))}")
    output.append("")

    p = {3: p3}
    keys = {1: k1, 2: k2}

    output.append("=" * len_spliter)
    output.append("ОБРАЩЕНИЕ 3-ГО ЦИКЛА")
    output.append("=" * len_spliter)
    output.append("Операция: p(2) = p(3) XOR k(3)")
    output.append(f"  p(3) = {p[3]}")
    output.append(f"  k(3) = {k3}")
    p[2] = xor(p[3], k3)
    output.append(f"  p(2) = {p[2]}")
    output.append("")

    for round_num in range(2, 0, -1):
        k = keys[round_num]
        next_round = round_num - 1

        output.append("=" * len_spliter)
        output.append(f"ОБРАЩЕНИЕ {round_num}-ГО ЦИКЛА")
        output.append("=" * len_spliter)

        output.append("Шаг 1. Обратная перестановка P:")
        output.append(f"  Вход:  p({round_num}) = {p[round_num]}")
        p_after_p = ""
        for p_idx in pb:
            p_after_p += p[round_num][p_idx]
        output.append(f"  После P^-1: {p_after_p}")

        output.append("Шаг 2. Обратное S-преобразование (4 бита + 4 бита):")
        left_hex = int(p_after_p[:4], 2)
        right_hex = int(p_after_p[4:], 2)
        output.append(
            f"  Левая половина:  {p_after_p[:4]} = {left_hex} -> "
            f"S^-1[{left_hex}] = {sb[left_hex]}")
        output.append(
            f"  Правая половина: {p_after_p[4:]} = {right_hex} -> "
            f"S^-1[{right_hex}] = {sb[right_hex]}")
        p_after_s = add_zero(bin(sb[left_hex])[2:], 4) + \
            add_zero(bin(sb[right_hex])[2:], 4)
        output.append(f"  После S^-1: {p_after_s}")

        output.append(f"Шаг 3. XOR с k({round_num}):")
        output.append(f"  {p_after_s} XOR {k}")
        p[next_round] = xor(p_after_s, k)
        output.append(f"  p({next_round}) = {p[next_round]}")
        output.append("")

    output.append("=" * len_spliter)
    output.append("ИТОГ")
    output.append("=" * len_spliter)
    output.append(f"p(3) = {p[3]}  (шифртекст)")
    output.append(f"p(2) = {p[2]}")
    output.append(f"p(1) = {p[1]}")
    output.append(f"p(0) = {p[0]}  (открытый текст)")

    return "\n".join(output)


sb = "15 12 8 2 4 9 1 7 5 11 3 14 10 0 6 13"
pb = "1 8 3 5 7 4 6 2"

k1 = "01010101"
k2 = "11111111"
k3 = "10101010"
p3 = "00110000"

# print(
#     solve_blocks_encryption(sb, pb, k1, k2, k3, p3)
# )
