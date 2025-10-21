# routes/routesExtension.py
from flask import Blueprint, request, jsonify

extension = Blueprint("extension_bp", __name__)

@extension.route('/')
def index():
    return "ok"

@extension.route('/save_data', methods=['POST'])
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
