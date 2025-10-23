from flask import Blueprint, request, jsonify
from ai.aiGemini import analyze_product
from db import save_data

routesAi = Blueprint("routesAi", __name__)

@routesAi.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()

    if isinstance(data, dict) and "data" in data:
        data = data["data"]

    result = analyze_product(data)

    r = {"data": data, "ai_result": result}
    save_data(r)
    return jsonify(result)
