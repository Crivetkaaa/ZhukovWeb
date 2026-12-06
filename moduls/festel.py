p_block = None
s_block = None


def add_zero(a, true_len):
    if len(a) < true_len:
        zeros = true_len - len(a)
        a = "0"*zeros + a
    return a


def iteration_with_steps(r_open, k):
    xor_res = ''.join(map(str, [(int(i)+int(j)) %
                      2 for i, j in zip(r_open, k)]))

    rl = xor_res[0:len(xor_res)//2]
    rr = xor_res[len(xor_res)//2:]

    rl_dec = int(rl, 2)
    rr_dec = int(rr, 2)
    sl = s_block[rl_dec]
    sr = s_block[rr_dec]
    al = add_zero(bin(sl)[2:], len(rl))
    ar = add_zero(bin(sr)[2:], len(rr))

    p_in = al + ar
    p_out = ''
    for p in p_block:
        p_out += p_in[int(p)]

    return p_out, xor_res, rl, rr, rl_dec, rr_dec, sl, sr, al, ar, p_in


def open_s_block(outputs: list):
    i = 0
    for s in s_block:
        outputs.append(f"S({i}) = {add_zero(bin(s)[2:], 4)}")
        i += 1


def get_festel(s_b, p_b, k1, k2, k3, k4, o_t):
    global p_block, s_block
    p_block = p_b
    s_block = s_b
    p_block = list(map(int, p_block.split(" ")))
    s_block = list(map(int, s_block.split(" ")))

    outputs = []
    open_s_block(outputs)

    open_text = o_t
    l_open = open_text[0:len(open_text)//2]
    rr_open = open_text[len(open_text)//2:]
    ks = [k1, k2, k3, k4]

    for round_num, k in enumerate(ks, start=1):
        (f_out, xor_res, rl, rr, rl_dec, rr_dec,
         sl, sr, al, ar, p_in) = iteration_with_steps(rr_open, k)

        new_r = ''.join(map(str, [(int(i)+int(j)) %
                        2 for i, j in zip(l_open, f_out)]))

        outputs.append(f"Раунд {round_num}:")
        outputs.append(
            f"· p_r({round_num-1}) ⊕ k({round_num}) = {rr_open} ⊕ {k} = {xor_res}")
        outputs.append(f"· {rl} -> {rl_dec} -> S({rl_dec}) = {sl} -> {al}")
        outputs.append(f"· {rr} -> {rr_dec} -> S({rr_dec}) = {sr} -> {ar}")
        outputs.append(f"· Вход P-блока : {p_in}")
        outputs.append(f"· Выход P-блока: {f_out}")
        outputs.append(f"· p({round_num}) = {l_open} {f_out}")
        outputs.append("-" * 50)

        l_open, rr_open = rr_open, new_r

    outputs.append(f"\nИтоговый шифртекст: {l_open} {rr_open}")

    result_text = "\n".join(outputs)

    return result_text


p = "0 7 2 4 6 3 5 1"
s = "15 12 8 2 4 9 1 7 5 11 3 14 10 0 6 13"
k1 = "11111111"
k2 = "01010101"
k3 = "10101010"
k4 = "11111111"
ks = [k1, k2, k3, k4]
