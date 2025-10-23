# routes/routesExtension.py
from flask import Blueprint, request, jsonify

extension_bp = Blueprint("extension", __name__)

@extension_bp.route('/')
def index():
    return "ok"

@extension_bp.route('/save_data', methods=['POST'])
def save_data():
    data = request.get_json()
    if not data:
        return jsonify({"status": "error", "message": "Không nhận được dữ liệu"}), 400

    print("Dữ liệu nhận được:", data)
    return jsonify({
        "status": "success",
        "message": "Đã nhận dữ liệu thành công",
        "received": data
    })
