# aiGemini.py
import json
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()  # Load GEMINI_API_KEY từ .env

def analyze_product(data):
    """
    Nhận dữ liệu sản phẩm thật, gửi sang Gemini để phân tích độ tin cậy.
    Trả về dict gồm: product_score, seller_score, trust_score, content.
    """
    if not data:
        raise ValueError("Không có dữ liệu sản phẩm để phân tích")

    # Chuyển dữ liệu sản phẩm thành JSON string
    product_json = json.dumps(data, ensure_ascii=False, indent=2)

    prompt = f"""
Bạn là hệ thống đánh giá độ tin cậy sản phẩm trên sàn thương mại điện tử.
Phân tích sản phẩm dựa trên dữ liệu sau và trả về JSON duy nhất:

{product_json}

Format JSON trả về:
{{
  "content": "<lý do chấm điểm>",
  "product_score": 0-60,
  "seller_score": 0-40,
  "trust_score": 0-100
}}
"""

    # Cấu hình Gemini
    api_key = os.getenv("GEMINI_API_KEY")
    genai.configure(api_key=api_key)

    # Chọn model mới
    model = genai.GenerativeModel("gemini-2.5-flash")

    # Gọi AI
    response = model.generate_content(prompt, generation_config={"temperature": 0.2})
    result_text = response.text.strip()

    # Parse JSON từ kết quả trả về
    try:
        start = result_text.find("{")
        end = result_text.rfind("}") + 1
        json_str = result_text[start:end]
        data_result = json.loads(json_str)
    except Exception as e:
        data_result = {
            "error": f"Lỗi phân tích JSON: {str(e)}",
            "raw_output": result_text
        }

    # In ra terminal
    print("===== Kết quả phân tích AI =====")
    print(json.dumps(data_result, ensure_ascii=False, indent=2))
    print("===============================")

    return data_result
