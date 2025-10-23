from flask import Blueprint, request, jsonify
from crawlsWeb.crawlManager import crawl_and_process
from db import save_data

crawl_bp = Blueprint("crawl_bp", __name__)

@crawl_bp.route("/analyze", methods=["POST"])
def analyze_route():
    try:
        data = request.get_json()
        url = data.get("url")
        platform = data.get("platform")
        print(f"Nhận yêu cầu phân tích: {url} ({platform})")
        result = crawl_and_process(url)
        save_data(result)
        return jsonify(result), 200
    except Exception as e:
        print("Lỗi route /api/crawl/analyze:", e)
        return jsonify({
            "data": None,
            "ai_result": None,
            "error": str(e)
        }), 500
