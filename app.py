from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("kalkulator.html")

@app.route("/api/logic", methods=["POST"])
def calculate_logic():
    data = request.json or {}
    a = int(data.get("a", 0))
    b = int(data.get("b", 0))
    gate = data.get("gate", "AND").upper()

    gates = {
        "AND": lambda x, y: x & y,
        "OR": lambda x, y: x | y,
        "XOR": lambda x, y: x ^ y,
        "NAND": lambda x, y: int(not (x & y)),
        "NOR": lambda x, y: int(not (x | y)),
        "XNOR": lambda x, y: int(not (x ^ y)),
    }

    result = gates[gate](a, b)

    truth_table = [
        {"A": x, "B": y, "Output": gates[gate](x, y)}
        for x in [0, 1]
        for y in [0, 1]
    ]

    return jsonify({"ok": True, "result": result, "truth_table": truth_table})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7860))
    app.run(host="0.0.0.0", port=port)
