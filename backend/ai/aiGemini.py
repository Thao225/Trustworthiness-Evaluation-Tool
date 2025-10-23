# aiGemini.py
import json
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()  # Load GEMINI_API_KEY từ .env

def analyze_product(data):

    if not data:
        raise ValueError("Không có dữ liệu sản phẩm để phân tích")

    # Chuyển dữ liệu sản phẩm thành JSON string
    product_json = json.dumps(data, ensure_ascii=False, indent=2)

    prompt = f"""
Bạn là hệ thống đánh giá độ tin cậy sản phẩm trên sàn thương mại điện tử.
Phân tích sản phẩm dựa trên dữ liệu sau và trả về JSON duy nhất:

{product_json}

      ## QUY TẮC CHẤM ĐIỂM
    
        ### 1. ĐÁNH GIÁ SẢN PHẨM (tối đa 60 điểm)
    
        #### 1.1. Tương thích giữa ảnh sản phẩm và ảnh bình luận (5 điểm)
        - Không có ảnh: 0 điểm  
        - Có ảnh: Điểm = (Phần trăm tương đồng × 10) / 2
    
        #### 1.2. Nội dung đánh giá (ảo/thật) (15 điểm)
        Điểm = (Tổng điểm các đánh giá) / (Tổng số đánh giá).
        Cách tính điểm từng đánh giá:
        - Mỗi nội dung đánh giá → 15 điểm.
         Nếu đánh giá:
         Không liên quan sản phẩm → trừ 10 điểm.
         Ngôn ngữ thiếu tự nhiên, nghi là bot → trừ 5 điểm.
        - Không có nội dung → 0 điểm.
    
        #### 1.3. So sánh giá với thị trường (20 điểm)
        - ±10% → 10 điểm  
        - ±30% → 5-9 điểm  
        - Lệch >30% → 1–5 điểm

    
        #### 1.4. Lượt mua + lượt đánh giá + số sao (20 điểm)
        Công thức:
        [((Số sao / 5) × 0.5) + ((Lượt đánh giá / (Lượt đánh giá + Lượt mua)) × 0.2) + ((Lượt mua / (Lượt mua + 1000)) × 0.3)] × 20
    
        #### 1.5 Độ chênh lệch giữa giá gốc và giá hiện tại (10 điểm)
        Độ chênh lệch = (giá gốc - giá hiện tại) / giá gốc
        Nếu:
            độ chênh lệch <= 0.1 -> 10 điểm
            0.1<độ chênh lệch <= 0.7 -> 10-(10 x độ chênh lệch) điểm
            độ chênh lệch >0.7 -> 0 điểm

        ---
    
        ### 2. HÀNH VI NGƯỜI BÁN (tối đa 40 điểm)
    
        #### 2.1. Loại cửa hàng (15 điểm)
        - Mall / Official / LazMall / TikTokShop Mall → 15 điểm  
        - Không có → 5–10 điểm  
    
        #### 2.2. Tỷ lệ phản hồi + vận chuyển (10 điểm)
        - Nếu có cả 2: lấy trung bình cộng.  
        - Nếu chỉ có 1:
          + Tỷ lệ phản hồi:
             ≥95% → 10 điểm  
             80–94% → 7 điểm  
             50–79% → 4 điểm  
             <50% → 0 điểm  
          + Tỷ lệ vận chuyển:
             95% → 10 điểm  
             80–94% → 7 điểm  
             50–79% → 4 điểm  
             <50% → 0 điểm  
        - Nếu không có cả 2 thông tin: 5 điểm.
    
        #### 2.3. Số năm hoạt động của shop (5 điểm)
        Nếu không có: 2.5 điểm  
        Nếu có: 
        >3 năm: 5 điểm  
        1–3 năm: 3 điểm  
        <1 năm: 1 điểm
    
        #### 2.4. Uy tín cửa hàng (10 điểm)
        - Shopee: theo số người theo dõi  
          - >10.000 → 10 điểm  
          - 5.000–10.000 → 8 điểm  
          - 1.000–5.000 → 5 điểm  
          - <1.000 (và >0) → 3 điểm  
          - 0 hoặc không có → 2 điểm  
        - Tiki: theo số sao đánh giá cửa hàng  
          - 5 sao → 10 điểm  
          - 4.5–4.9 sao → 9 điểm  
          - 4.0–4.5 sao → 7 điểm  
          - 3–4 sao → 5 điểm  
          - <3 sao → 0 điểm  

Format JSON trả về:
{{
  "content": "<đưa ra kiến nghị>",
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
    response = model.generate_content(prompt, generation_config={"temperature": 0.5})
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
