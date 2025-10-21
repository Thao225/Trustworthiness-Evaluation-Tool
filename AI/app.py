#File flask API : tiếp thị nhận dữ liệu
from flask import Flask, request, jsonify
from ai_services import AnalyzeProduct
from db_config import save_data

app = Flask(__name__)

@app.route('/analyze', methods=['POST'])  # Định nghĩa API endpoint
def analyze():
    try:
        data=request.get_json() # yêu cầu lấy dữ liệu JSON

        result=AnalyzeProduct(data) #Gọi hàm gemini, lưu kết quả phân tích vào result
        # save_data(data,result)    #Phải import thêm đối tượng chung data
        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)})


if __name__ == '__main__':
    app.run(debug=True)







