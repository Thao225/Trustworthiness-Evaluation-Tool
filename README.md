# Trustworthiness-Evaluation-Tool

## 🚀 Luồng Hoạt Động Extension

### 1️⃣ Mở Extension
- Người dùng click vào biểu tượng extension trên trình duyệt.  
- Giao diện `popup.html` xuất hiện với hai nút:
  - **"Phân tích"** – thực hiện phân tích sản phẩm hiện tại.  
  - **"Lịch sử"** – xem lại các sản phẩm đã phân tích.

---

### 2️⃣ Nhấn nút **"Phân tích"**
- `popup.html` lắng nghe sự kiện nhấn nút **Phân tích**.
- Gọi phương thức `getSelector()` để lấy **bộ selector tương ứng** với trang web hiện tại (Shopee, Lazada, Tiki...).
- Gọi `extractData(selectors)` để **trích xuất thông tin cần thiết** như:
  - Thông tin sản phẩm  
  - Hành vi bán hàng
  - Bình luận
  - ...

- Sau đó, dữ liệu được **gửi đến AI để phân tích**.  
  AI xử lý và trả về kết quả (ví dụ: độ tin cậy, nhận xét, gợi ý mua hàng...).

- Kết quả phân tích được:
  - **Hiển thị ngay trên giao diện** `popup.html`.  
  - **Lưu lại** trong **database (server)** và **Chrome Local Storage**.

---

### 3️⃣ Nhấn nút **"Lịch sử"**
- Giao diện `history.html` được hiển thị, chứa:
  - Danh sách các sản phẩm đã từng được phân tích.  
  - Mỗi mục hiển thị tên sản phẩm, giá, ngày phân tích, độ tin cậy...

- Dữ liệu này được **đọc từ Chrome Local Storage**.  
- Khi nhấn nút **"Quay lại"**, giao diện sẽ trở về `popup.html`.

---

## 🧠 Công Nghệ Sử Dụng

| Thành phần | Mô tả |
|-------------|--------|
| **Manifest V3** | Cấu hình Chrome Extension |
| **JavaScript (ES6)** | Xử lý sự kiện, cào dữ liệu DOM |
| **Flask (Python)** | Backend xử lý và gọi AI |
| **Gemini API** | Phân tích thông tin sản phẩm |
| **Chrome Storage API** | Lưu lịch sử phân tích cục bộ |

---

## 📂 Cấu trúc thư mục
```bash
extension/
│
├── history
│   ├── history.css
│   ├── history.html
│   └── history.js
├── popup
│   ├── popup.css
│   ├── popup.html
│   └── popup.js
├── scripts/
│   ├── selectors/
|   │   ├── getterSeclectors.js
|   │   ├── selectorsLazada.js
|   │   ├── selectorsShopee.js
|   │   ├── selectorsTiki.js
|   │   └── selectorsTiktokShop.js
│   └── utils/
|   │   ├── extractData.js
|   │   └── localStorage.js
├── background.js
├── content.js
└── manifest.json
```
