from flask import Blueprint, request, jsonify
from crawlsWeb.crawlManager import crawl_and_process

crawl_bp = Blueprint("crawl_bp", __name__)

@crawl_bp.route("/analyze", methods=["POST"])
def crawl_analyze():
    data = request.get_json()
    url = data.get("url")

    if not url:
        return jsonify({"error": "URL không được để trống"}), 400

    try:
        result = crawl_and_process(url)  # <- crawl + sanitize + AI
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
