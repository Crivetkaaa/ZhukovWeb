def generate_fec_code(registers: list[str], start_registers: list[str],
                      len_message: int, text: str):
    outputs = []
    all_ans = []
    i = 1
    for register, start_register in zip(registers, start_registers):
        ans = reg0(start_register, register)
        all_ans.append(ans[0:16])
        outputs.append(f"Заполнение регистра {i}")
        outputs += output(ans)
        outputs.append(f"Заполн. регистр: {ans[0:16]}")
        i += 1
        outputs.append("")

    gamma = []
    for i in range(len(all_ans[-1])):
        if all_ans[-1][i] == 1:
            gamma.append(all_ans[0][i])
        else:
            gamma.append(all_ans[1][i])

    outputs.append("\nПолучение гаммы")
    outputs.append(f"Упр регистр\t: {''.join(map(str, all_ans[-1]))}")
    outputs.append(f"Регистр 0\t: {''.join(map(str, all_ans[0]))}")
    outputs.append(f"Регистр 1\t: {''.join(map(str, all_ans[1]))}")
    outputs.append(f"Гамма\t\t: {''.join(map(str, gamma))}")

    outputs.append("\nПолучение шифртекста")
    outputs.append(f"Гамма\t\t: {''.join(map(str, gamma))}")
    outputs.append(f"Текст\t\t: {text}")

    result = "".join(str(int(x) ^ int(y))
                     for x, y in zip(''.join(map(str, gamma)), text))

    outputs.append(f"Шифртекст\t: {result}")
    print("\n".join(outputs))
    return "\n".join(outputs)


def reg0(a0, r1):
    ans = []
    while len(ans) < 20:
        ans.append(int(a0[0]))
        a0 = a0[1:] + "".join(str(sum([int(r1[i]) * int(a0[i])
                              for i in range(len(r1)-1)]) % 2))
    return ans


def output(reg: dict):
    outputs = []
    for i in range(len(reg)-4):
        outputs.append(
            f"{i})\t {reg[i:i+4]} -> {reg[i+1:i+5]}"
        )
    return outputs
