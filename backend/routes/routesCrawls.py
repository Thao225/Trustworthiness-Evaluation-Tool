from flask import Blueprint, request, jsonify
from crawlsWeb.crawlManager import crawl_by_platform
import json
import traceback

crawl_bp = Blueprint("crawl", __name__)

@crawl_bp.route("/crawl", methods=["POST"])
def crawl():
    try:
        # Nhận dữ liệu từ frontend
        data = request.get_json()
        url = data.get("url")
        platform = data.get("platform", "")  # mặc định là ""

        if not url:
            return jsonify({"error": "Thiếu URL để phân tích"}), 400

        # Gọi hàm crawl
        product_data = crawl_by_platform(url)

        # Gửi kết quả về frontend
        return jsonify({
            "message": "Phân tích thành công",
            "data": product_data
        }), 200

    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400

    except Exception as e:
        print(" Lỗi phân tích:", e)
        traceback.print_exc()
        return jsonify({"error": f"Phân tích thất bại: {str(e)}"}), 500
