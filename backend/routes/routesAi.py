from flask import Blueprint, request, jsonify
from ai.aiGemini import analyze_product

routesAi = Blueprint("routesAi", __name__)

@routesAi.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    result = analyze_product(data)
    return jsonify(result)
