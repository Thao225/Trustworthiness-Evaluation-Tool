from flask import Flask, request, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)


@app.route('/')
def index():
    return "ok"


@app.route('/api/save_data', methods=['POST'])
def save_data():
    data = request.get_json()
    print("Dữ liệu nhận được:", data)

    return jsonify({
        "status": "success",
        "message": "Đã nhận dữ liệu thành công",
        "received": data
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
