from flask import Flask, request, jsonify

app = Flask(__name__)

exchange_rates = {
    ("USD","INR"): 83,
    ("INR","USD"): 0.012,
    ("USD","EUR"): 0.92,
    ("EUR","USD"): 1.08,
    ("USD","GBP"): 0.79,
    ("GBP","USD"): 1.27,
    ("USD","JPY"): 148.5,
    ("JPY","USD"): 0.0067,
    ("USD","SGD"): 1.35,
    ("SGD","USD"): 0.74,
    ("INR","EUR"): 0.011,
    ("EUR","INR"): 89.0,
    ("SGD","EUR"): 0.66,
    ("EUR","SGD"): 1.52
}


@app.route("/convert")
def convert():
    f = request.args.get("from")
    t = request.args.get("to")
    a = float(request.args.get("amount"))
    return jsonify(a * exchange_rates[(f, t)])

@app.route("/rate")
def rate():
    f = request.args.get("from")
    t = request.args.get("to")
    return jsonify({"rate": exchange_rates[(f, t)]})

if __name__ == "__main__":
    app.run(debug=True)
