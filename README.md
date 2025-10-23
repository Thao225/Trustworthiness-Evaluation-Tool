# SensePro tools

## Giới thiệu công cụ SensePro

Công dụng: Công cụ hỗ trợ người mua hàng đánh giá độ tin cậy sản phẩm trên các sàn thương mại điện tử.
Bối cảnh : Thời đại chuyển đổi số, công nghệ phát triển, hàng loạt những hoạt động của con người được thực hiện trực tuyến, đặc biệt có trao đổi hàng hóa hay nói cách khác là thương mại điện tử. Tuy nhiên, người tiêu dùng lại gặp khó khăn trong việc phân biệt hàng thật, hàng giả trên sàn thương mại. Trên các nền tảng mua sắm, nhiều sản phẩm bị làm giả hoặc quảng cáo sai sự thật. Người tiêu dùng thường chỉ dựa vào hình ảnh và đánh giá ảo. 
***SensePro được phát triển nhằm hỗ trợ người tiêu dùng nhận diện và đánh giá độ tin cậy của sản phẩm, giúp quá trình mua sắm trở nên an toàn và minh bạch hơn.***

---

## Giải pháp

### Giải pháp 1: Đánh giá dựa vào liên kết sản phẩm
Người dùng cung cấp liên kết sản phẩm (url) cho hệ thống. Hệ thống sẽ tiếp nhận liên kết của sản phẩm và tiến hành phân tích sản phẩm. Sau đó, người dùng sẽ nhận được những thông tin về sản phẩm và đặc biệt là độ tin cậy của sản phẩm cùng với những khuyến nghị bổ ích.

### Giải pháp 2: Chrome Extension 
Người dùng có thể sử dụng tiện ích mở rộng (Chrome Extension) để đánh giá sản phẩm. Sau khi tích hợp, người dùng có thể nhận được đánh giá và những khuyến nghị bổ ích trên sản phẩm mà họ đang xem xét.

---

## 🧠 Công Nghệ Sử Dụng

| **Thành phần** | **Ứng dụng trong dự án** |
|----------------|---------------------------|
| **Manifest V3** | Cấu hình Chrome Extension |
| **JavaScript (ES6)** | Xử lý DOM và sự kiện trong Extension |
| **ReactJS** | Xây dựng giao diện Website |
| **Flask (Python)** | Backend xử lý, giao tiếp giữa Extension, Website với AI |
| **Gemini API (Google AI)** | Phân tích dữ liệu sản phẩm bằng AI |
| **MySQL** | Lưu trữ dữ liệu sản phẩm và lịch sử phân tích |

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

---

##Hướng dẫn cài đặt

---

## Mô hình phần mềm

---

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

## License 

Lý do lựa chọn GPL 3.0 License:
- Bảo vệ mã nguồn mở: Bắt buộc bất kỳ ai phân phối phiên bản sửa đổi mã nguồn đều phải phát hành mã nguồn của phiên bản đó dưới dùng giấy phép GPL 3.0. Hay nói cách khác dự án và các phiên bản khác của nó sẽ luôn là mã nguồn mở. Do đó đây là điểm mạnh nhất và cơ bản nhất. 
- Bảo vệ người dùng khỏi "Tivoization": Cho phép người dùng cài đặt và chạy phiên bản phần mềm đã được sửa đổi trên thiết bị đó. Điều này rất quan trọng khi bảo vệ quyền tự do của người dùng.
- Bảo vệ bằng sáng chế rõ ràng và mạnh mẽ : Không chỉ bảo vệ những người đóng góp vào dự án mà còn bảo vệ toàn bộ người dùng.
- Tương thích giấy phép: Có thể đưa mã nguồn Apache 2.0 vào một dự án GPL 3.0 nhưng không thể làm ngược lại. Vì lẽ đó, việc hợp tác và tận dụng mã nguồn mở khác trở nên dễ dàng hơn.

---

## Nhóm sinh viên thực hiện 

| **STT** | **Họ và tên** | **Mã số sinh viên** | **Vai trò** | **Phương thức liên lạc** |
|:-------:|----------------|----------------------|--------------|---------------------------|
| 1 | **Hồ Thị Ngọc Trinh** | 2351050189 | Trưởng nhóm, Back-end Extension | 📧 2351050189trinh@ou.edu.vn |
| 2 | **Lê Thị Mai Hồng** | 2351050049 | Database, Back-end Website | 📧 lethimaihong05s@gmail.com |
| 3 | **Bùi Thiên Hương Thảo** | 2351050165 | Back-end Website, Front-end Extension + Website | 📧 2351050165thao@ou.edu.vn |

Mục đích liên hệ: Nếu có bất kỳ câu hỏi nào về dự án, báo cáo lỗi hoặc muốn thảo luận về mã nguồn, vui lòng liên hệ trực tiếp qua email của trưởng nhóm.
