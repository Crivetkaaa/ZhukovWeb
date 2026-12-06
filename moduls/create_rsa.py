def rsa_create(p, q, e, x, y):
    output = []
    n = p*q
    fi_n = (p-1)*(q-1)

    if fi_n % e != 1:
        return f"e должно быть взаимопросто с fi_n ({fi_n})"

    output.append(f"n = p * q = {p} * {q} = {n}")
    output.append(f"fi_n = (p-1)(q-1) = ({p}-1)({q}-1) = {fi_n}")
    output.append("Закрытый ключ вычисляется:\n\t(d*e)mod(n)=1")
    output.append("Тут алгоритм Евклида туда сюда делай")

    d = pow(e, -1, fi_n)
    output.append(f"d = {d}")
    output.append("Шифртекст = x^e mod(n)")
    output.append(f"{int(x, 2)}^{e} mod({n})")

    c = int(x, 2)**e % n
    output.append(f"Шифртекст = {c}")
    output.append(f"Шифртекст = {bin(c)[2:]}")

    output.append(
        f"\nМне было лень реализовывать китайскую теорему так что чисто для проверки")
    output.append(f"m = y^d mod(n)")
    output.append(f"m = {int(y, 2)}^{d} mod({n})")

    m = int(y, 2)**d % n
    output.append(f"Текст = {m}")
    output.append(f"Текст = {bin(m)[2:]}")
    return "\n".join(output)


# p = 227
# q = 233

# e = 3

# x = "101010101010101"
# y = "101010101010101"

# print(rsa_create(p, q, e, x, y))
