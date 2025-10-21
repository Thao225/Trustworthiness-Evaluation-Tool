#File chứa các hàm gọi gemini

import json #dùng để chuyển đổi dữ liệu qua lại giữa chuỗi JSON và đối tượng Python
from datetime import datetime
import google.generativeai as genai


def AnalyzeProduct(data): #Đối tượng data là đối tượng chung
    prompt = f"""
        Bạn là hệ thống đánh giá độ tin cậy sản phẩm trên các sàn thương mại điện tử (Shopee, Tiki, Lazada, TikTokShop, Amazon, ...). 
        Hãy tính toán và phân tích độ tin cậy của sản phẩm dựa trên các tiêu chí định lượng và định tính dưới đây.
    
        ---
    
        ### DỮ LIỆU ĐẦU VÀO:
        
        Sàn thương mại: Tiktok shop
    
        **Thông tin sản phẩm:**
        - Link sản phẩm : https://vt.tiktok.com/ZSHvJPXBsNMSw-OwDMV/
        - link ảnh sản phẩm: https://p16-oec-sg.ibyteimg.com/tos-alisg-i-aphluv4xwc-sg/6ad23fe1e2c942b99627b3ab87683371~tplv-aphluv4xwc-resize-webp:800:800.webp?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my2&from=1826719393   
        - Tên: PERFECT DIARY PHẤN PHỦ NẮP VÀNG KIỀM DẦU MỎNG NHẸ,7g phan phu phấn phủ
        - Giá gốc: 472000.0
        - Giá hiện tại: 219000.0
        - Lượt đánh giá: 9600.0
        - Lượt bán: 155200.0
        - Điểm đánh giá trung bình: 4.8
    
        **Thông tin cửa hàng:**
        - Tên cửa hàng: Perfectdiary.vn
        - Lượt đánh giá shop: 9600
        - Điểm đánh giá cửa hàng: None
        - Tỷ lệ phản hồi: 100 %
        - Tỷ lệ vận chuyển: 81 %
        - Số năm hoạt động: None            
        - Người theo dõi: None
        - Chính hãng:     None
    
        **Bình luận sản phẩm (một số mẫu):**
        "
            star: 5
            comment:Hộp nhìn đẹp, mình mua tone 2 nhưng ko phải quá trắng sáng đâu ạ. Mỏng nhẹ rất thích hợp
            Images:
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/ee9684b5ba3b43b0af79c0415e303e93~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/7045af811abd403c9d9f6af7ac4e44f3~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/5031c0421c574d9284e948493e475566~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/36008e711981443ab50c836d6327f1a8~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
        "
        "
            star: 5
            comment:Dùng thích vch sợ màu 02 sáng mà dùng tự nhiên lắm nhaaa
            Images:
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/fb088b91fcd34bee81ddf07908217ac3~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/b44829e1a5184df9961038b901b706b4~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/d345f3c921574ae58fc673e63336f952~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/45d34f533cb8427ab1f16e05f25faec8~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
        "
        "
            star: 5
            comment:Hàng QT nên giao hàng hơi lâu. Nhận đc sp ưng lắm. Shop gói hàng chắc chắn. Có bọc chống sốc. Đc tặng thêm 1 cái kẹp tóc đẹp dễ sợ với 1 hộp gi minh cũng ko biêt nữa kkkk
            Images:
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/be224bf990854805a5a09a48e228678f~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/5651cd22aba24e99bf0eb4c74838bc1c~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/6cbc22cc334744339efc7ee08655fa81~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/cc5bb307a39e4b5280dc68931ad1d48a~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
        "
        "
            star: 5
            Ncomment:Kiềm dầu tốt, di học đeo khẩu trang thì kiềm dầu cỡ 2-3 tiếng là thấy hơi đổ dầu nhẹ, mịn da nchung là nên mua nhe. Tui mua lần t2 rùi 🫶🏻
            Images:
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/a91badce8aff4c128bab09653192e176~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/c12d4cb8571a4e34b3c0fa906ebc0ae4~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/e651a46901604e0e9c0439f74e9006aa~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
                https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/74030e505af84f719dd506999f23f0f1~tplv-o3syd03w52-resize-jpeg:350:350.jpeg?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my&from=1826719393
        "
        
        ---
    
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
    
        ---
    
        ### KẾT QUẢ TRẢ VỀ (bắt buộc ở dạng JSON)
    
        Hãy tổng hợp toàn bộ điểm ở trên và đưa ra đánh giá cuối cùng:
    
        ```json
        {{
          "content": "<giải thích ngắn gọn, dể hiểu lý do chấm điểm>",
          "product_score": <số từ 0 đến 60>,
          "seller_score": <số từ 0 đến 40>,
          "trust_score": <số từ 0 đến 100>,
        }}
        
    """

    # Cấu hình Gemini
    genai.configure(api_key="AIzaSyC9JM6Fw5c_Qu8Xw7fMwARaK9Txri9-Snk")

    # Chọn model
    model = genai.GenerativeModel("gemini-2.5-flash")

    # Gọi AI
    response = model.generate_content(prompt)

    # Lấy text trả về
    result_text = response.text

    # Làm sạch và parse JSON
    try:
        start = result_text.find("{")
        end = result_text.rfind("}") + 1
        json_str = result_text[start:end]
        data = json.loads(json_str)
    except Exception as e:
        data = {"error": f"Lỗi phân tích JSON: {str(e)}", "raw_output": result_text}

    return data


if __name__ == "__main__":
    result=AnalyzeProduct(None)
    print(result)