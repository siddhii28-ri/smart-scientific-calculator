from flask import Flask, render_template, request, jsonify
from app import evaluate
app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/calculate", methods=["POST"])
def calculator():
    data = request.get_json()
    expression = data.get("expression", "")
    try:
        result = evaluate(expression)
        return jsonify({"result": str(result)})
    except Exception as error:
        return jsonify({"error": str(error)}), 400
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
    