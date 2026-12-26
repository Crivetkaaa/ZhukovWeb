from flask import Flask, render_template, request, jsonify
from moduls.slay import solve_slae
from moduls.log import solve_log
from moduls.moreChlenov import solve_polynomial_gcd
from moduls.gcd import solve_gcd
from moduls.pod import solve_permutation_power
from moduls.pod_count import solve_permutation_count_by_order
from moduls.simple_pod import found
from moduls.sp_block import solve_reverse
from moduls.gefe import generate_fec_code
from moduls.prim_chlen import solve_primitiv_chlen
from moduls.festel import get_festel
from moduls.find_pq import get_find_pq
from moduls.create_rsa import rsa_create
from moduls.el_primo import solve_elgamal
from moduls.blocks_encrypt import solve_blocks_encryption
from moduls.nesynk_register import solve_primitivity_batch

app = Flask(__name__)


def addDrink() -> str:
    return "\n\n Выпей пива за здоровье Хамзата"


@app.route("/", methods=['GET'])
def start():
    return render_template("index.html")


@app.route("/slay", methods=['GET'])
def slay():
    return render_template("slay.html")


@app.route("/log", methods=['GET'])
def log():
    return render_template("log.html")


@app.route("/polynomial", methods=['GET'])
def polynomial():
    return render_template("polynomial.html")


@app.route("/calculate", methods=['GET'])
def gcd():
    return render_template("gcd.html")


@app.route("/podstanovka", methods=['GET'])
def podstanovka():
    return render_template("podstanovka.html")


@app.route("/podstanovka_count", methods=['GET'])
def podstanovka_count():
    return render_template("pod_count.html")


@app.route("/podstanovka_simple", methods=['GET'])
def podstanovka_simple():
    return render_template("pod_simple.html")


@app.route("/sp_block", methods=['GET'])
def ps_block():
    return render_template("ps_block.html")


@app.route("/gefe", methods=['GET'])
def gefe():
    return render_template("gefe.html")


@app.route("/prim_mnogochlen", methods=['GET'])
def prim_chlen():
    return render_template("prim_chlen.html")


@app.route("/festel", methods=['GET'])
def festel():
    return render_template("festel.html")


@app.route("/find_pq", methods=['GET'])
def find_pq():
    return render_template("find_pq.html")


@app.route("/create_rsa", methods=['GET'])
def c_rsa():
    return render_template("create_rsa.html")


@app.route("/el_primo", methods=['GET'])
def el_primo_get():
    return render_template("el_primo.html")


@app.route("/blocks_encrypt", methods=['GET'])
def block_encrypt_get():
    return render_template("blocks_encrypt.html")


@app.route("/nesynk_register", methods=['GET'])
def nesynk_register_get():
    return render_template("nesynk_register.html")


@app.route("/nesynk_register", methods=['POST'])
def nesynk_register_post():
    data = request.get_json()
    fx1 = data['fx1']
    fx2 = data['fx2']
    fx3 = data['fx3']

    result = solve_primitivity_batch([fx1, fx2, fx3])

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/blocks_encrypt", methods=['POST'])
def blocks_encrypt_post():
    data = request.get_json()
    sb = data['s_block']
    pb = data['p_block']

    ks = [
        data['k1'],
        data['k2'],
        data['k3'],
    ]

    open_text = data['open_text']

    result = solve_blocks_encryption(sb, pb, *ks, open_text)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/el_primo", methods=['POST'])
def el_primo_post():
    data = request.get_json()
    p = int(data['p'])
    g = int(data['g'])
    y = int(data['y'])
    u = int(data['u'])
    v = int(data['v'])
    message = int(data['message'])
    k = int(data['k'])

    result = solve_elgamal(p, g, y, u, v, message, k)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/create_rsa", methods=['POST'])
def c_rsa_post():
    data = request.get_json()
    p = int(data['p'])
    q = int(data['q'])
    e = int(data['e'])
    x = data['x']
    y = data['y']

    result = rsa_create(p, q, e, x, y)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/find_pq", methods=['POST'])
def find_pq_post():
    data = request.get_json()
    n = int(data['n'])
    fi_n = int(data['fi_n'])

    result = get_find_pq(n, fi_n)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/festel", methods=['POST'])
def festel_post():
    data = request.get_json()
    sb = data['s_block']
    pb = data['p_block']

    ks = [
        data['k1'],
        data['k2'],
        data['k3'],
        data['k4'],
    ]

    open_text = data['open_text']

    result = get_festel(sb, pb, *ks, open_text)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/prim_mnogochlen", methods=['POST'])
def prim_chlen_post():
    data = request.get_json()
    s = str(data['a'])
    result = solve_primitiv_chlen(s)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/gefe", methods=['POST'])
def gefe_post():
    data = request.get_json()
    registers = data['registers']
    start_values = data['start_values']
    length = data['len']
    open_text = data['open_text']

    result = generate_fec_code(registers, start_values, length, open_text)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/sp_block", methods=['POST'])
def sp_block_post():
    data = request.get_json()
    s = data['s']
    result = solve_reverse(s)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/podstanovka_simple", methods=['POST'])
def podstanovka_simple_post():
    data = request.get_json()
    podsta = data['a']
    max_el = data['max_el']
    result = found(podsta, max_el)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/podstanovka_count", methods=['POST'])
def podstanovka_count_post():
    data = request.get_json()
    n = data["n"]
    k = data["k"]
    result = solve_permutation_count_by_order(n, k)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/podstanovka", methods=['POST'])
def podstanovka_post():
    data = request.get_json()
    podsta = data['permutation']
    step = data['power']
    result = solve_permutation_power(podsta, step)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/calculate", methods=["POST"])
def gcd_post():
    data = request.get_json()

    a = int(data["a"])
    b = int(data["b"])

    if a < 0 or b < 0:
        a = abs(a)
        b = abs(b)

    if a == 0 and b == 0:
        return jsonify({
            "error": "Оба числа не могут быть равны нулю одновременно."
        }), 400

    result = solve_gcd(a, b)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/polynomial", methods=["POST"])
def polynomial_post():
    data = request.get_json()

    a = data["dividend"].strip()
    b = data["divisor"].strip()

    if (
        not a
        or not b
        or set(a) - {"0", "1"}
        or set(b) - {"0", "1"}
    ):
        return jsonify({
            "error": (
                "Входные данные должны быть "
                "непустыми двоичными строками "
                "(только 0 и 1)."
            )
        }), 400

    result = solve_polynomial_gcd(a, b)

    return jsonify({
        "result": result + addDrink()
    })


@app.route("/log", methods=["POST"])
def log_post():
    data = request.get_json()
    p = int(data["p"])
    y = int(data["y"])
    result = solve_log(p, y)
    return jsonify({"result": result + addDrink()})


@app.route("/slay", methods=['POST'])
def slay_post():

    data = request.get_json()

    matrix = data["matrix"]
    field = data["field"]

    result = solve_slae(matrix, field)

    return jsonify({
        "result": result + addDrink()
    })


if __name__ == "__main__":
    app.run(
        host='0.0.0.0',
        port='5000'
    )
