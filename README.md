# SensePro tools

## Giới thiệu công cụ SensePro

Công dụng: Công cụ hỗ trợ người mua hàng đánh giá độ tin cậy sản phẩm trên các sàn thương mại điện tử.

Bối cảnh : Thời đại chuyển đổi số, công nghệ phát triển, hàng loạt những hoạt động của con người được thực hiện trực tuyến, đặc biệt có trao đổi hàng hóa hay nói cách khác là thương mại điện tử. Tuy nhiên, người tiêu dùng lại gặp khó khăn trong việc phân biệt hàng thật, hàng giả trên sàn thương mại. Trên các nền tảng mua sắm, nhiều sản phẩm bị làm giả hoặc quảng cáo sai sự thật. Người tiêu dùng thường chỉ dựa vào hình ảnh và đánh giá ảo. 

***SensePro được phát triển nhằm hỗ trợ người tiêu dùng nhận diện và đánh giá độ tin cậy của sản phẩm, giúp quá trình mua sắm trở nên an toàn và minh bạch hơn.***

---

## Giải pháp

### Giải pháp 1: 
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

### Cấu trúc chung
```bash
Reliability-Assessment-Tool/
│
├── backend/ # Xử lý logic và API Flask (server backend)
├── database/ # Cấu trúc và dữ liệu MySQL
├── docs/ # Tài liệu hướng dẫn và mô tả dự án
├── extension/ # Mã nguồn Chrome Extension
├── webapp/ # Giao diện React (Frontend)
├── node_modules/ # Thư viện NodeJS cài đặt
│
├── .venv/ # Môi trường ảo Python
├── requirements.txt # Thư viện Python cần thiết
├── setup.bat # Script cài đặt nhanh môi trường
├── LICENSE
└── README.md
```

### Cấu trúc backend
```bash
backend/
│
├── ai/
│   └── aiGemini.py                  
│
├── app/
│   └── __init__.py                  
│
├── crawlsWeb/                       
│   ├── selectors/
│   │   ├── __init__.py
│   │   ├── selectorsLazada.py
│   │   ├── selectorsManager.py
│   │   ├── selectorsTiki.py
│   │   └── selectorsTiktok.py
│   │
│   ├── __init__.py
│   ├── crawlManager.py              
│   └── crawlsCommon.py              
│
├── routes/                          
│   ├── __init__.py
│   ├── routesAi.py                  
│   ├── routesCrawls.py              
│   └── routesExtension.py                                 
│
├── .env                             
├── __init__.py
├── db.py                            
└── server.py
```

### Cấu trúc website

```
webapp/
│
├── public/
│   └── img/                         
│
├── src/
│   ├── api/
│   │   └── apiCrawl.js              
│   │
│   ├── components/                  
│   │   ├── Header.jsx               
│   │   ├── History.jsx              
│   │   ├── LeftColumn.jsx
│   │   ├── MiddleColumn.jsx
│   │   ├── ProgressCircle.jsx
│   │   └── RightColumn.jsx
│   │
│   ├── hooks/                            
│   │   ├── LocalStorage.jsx         
│   │   └── ProductsContext.jsx      
│   │
│   ├── pages/                       
│   │   ├── HistoryPage.jsx          
│   │   └── HomePage.jsx             
│   │
│   ├── styles/                      
│   │   ├── Header.css
│   │   ├── History.css
│   │   ├── index.css
│   │   ├── LeftColumn.css
│   │   ├── MiddleColumn.css
│   │   ├── ProgressCircle.css
│   │   └── RightColumn.css
│   │
│   ├── App.jsx                      
│   └── index.jsx                    
│
├── eslint.config.js
├── index.html                       
├── package.json
├── package-lock.json
└── vite.config.js

```

### Cấu trúc extension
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

## Hướng dẫn cài đặt
### Cài đặt chung
####  1. Tải dự án về máy
```bash
git clone <url>
```
#### 2. Cài đặt mô trường (Trong Terminal/PowerShell/CMD)
  + Cài đặt môi trường
  ```bash
  cd Reliability-Assessment-Tool
  ```
  ```
  python -m venv .venv
  ```
  + Kích hoạt môi trường:
    
    + Trong win:
    ```
    .venv\Scripts\activate
    ```
    + Trong macOs/Linux:
    ```
    source.venv/bin/activate
    ```
#### 3. Cài đặt thư viện
  + Cách 1 :
    ```
    pip install flask flask-cors requests openai python-dotenv mysql-connector-python playwright google-generativeai
    ```
  + Cách 2 :
    ```
    pip install -r requirements.txt
    ```
---   
### Đối với Website
  + Font-end (React):
    1. Di chuyển thư mục
       ```
       cd webapp
       ```
    2. Cài đặt thư viện cần thiết
       ```
        npm init -y
        npm install react react-dom axios react-router-dom
        npm install react-icons recharts
        npm install
       ```
     3. Chạy Website
        ```
        npm run dev
        ```
        **Nếu gặp lỗi khi chạy npm run dev, hãy kiểm tra file package.json:**
    ```
      Mở file package.json và đảm bảo có đoạn:
      
      "scripts": {
        "dev": "vite",
        "build": "vite build",
        "lint": "eslint .",
        "preview": "vite preview"
      }
    ```

      **Nếu chưa có, hãy thêm vào rồi chạy lệnh sau để cài Vite plugin:**
    ```
    npm install @vitejs/plugin-react --save-dev
    ```

      **Sau đó chạy lại:**
    ```
    npm run dev
    ```

    **Mở trình duyệt và truy cập địa chỉ:**
    ```
    http://localhost:5173
    ```

  + Back-end
    ```
    python backend\server.py
    ```
--- 

### Đối với Extension
#### 1. Mở Chrome
Truy cập chrome://extensions/
Bật Developer mode

#### 2. Tải extension lên

Chọn Load unpacked -> Chọn thư mục extension/ trong dự án.

#### 3. Kiểm tra popup

Click biểu tượng extension -> Thử bấm “Phân tích sản phẩm”.

---
### Lưu trữ dữ liệu

#### 1. Cài đặt MySQL
#### 2. Import file `database\productdb.sql` vào MySQL
#### 3. Tại file `db.py` cập nhật thông tin tài khoản MySQL của bạn

---

## 🚀 Luồng Hoạt Động Website

### 1️⃣ Trang chủ

- Người dùng mở giao diện web (ReactJS).
- Tại ô nhập liệu, người dùng dán URL sản phẩm.
- Khi nhấn Phân tích, gọi hàm crawlAndAnalyze(url) từ crawlApi.js gửi một request POST đến endpoint: http://localhost:5000/api/crawl/analyze
- Route /api/crawl/analyze nhận yêu cầu POST. Gọi hàm crawl_and_process(url) xử lý dữ liệu:
	+ Crawl dữ liệu sản phẩm
	+ Dữ liệu sau khi crawl Gửi sang AI để phân tích
- crawlAndAnalyze() nhận JSON trả về. Khi nhận phản hồi thành công:
	+ Giao diện hiển thị kết quả AI và thông tin sản phẩm trong giao diện React
	+ Đồng thời lưu dữ liệu vào Local Storage.
- Nếu có lỗi: Hiển thị thông báo “Phân tích thất bại”.
- Nếu người dùng nhấn “Hủy” giữa chừng, AbortController sẽ dừng request.

### 2️⃣ Trang lịch sử
- Nhấn nút "Lịch sử" sẽ mở giao diện trang lịch sử
- Khi mở trang này : Gọi getHistory() từ utils/localStorage.js để lấy danh sách các lần phân tích trước đó.
- Sau đó giao diện sẽ hiện thị thông tin của các sản phẩm từng phân tích.
- Có thể thêm nút Xóa lịch sử nếu muốn dọn dữ liệu.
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
  - **Lưu lại** trong **database** và **Chrome Local Storage**.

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

## Liên kết sản phẩm trình bày

[Xem chi tiết tại đây](https://www.canva.com/design/DAG2hlVAH2E/yNCk_4OmH1r_eneyntSCUg/edit)

---

## Nhóm sinh viên thực hiện 

| **STT** | **Họ và tên** | **Mã số sinh viên** | **Vai trò** | **Phương thức liên lạc** |
|:-------:|----------------|----------------------|--------------|---------------------------|
| 1 | **Hồ Thị Ngọc Trinh** | 2351050189 | Trưởng nhóm, Back-end Extension | 📧 2351050189trinh@ou.edu.vn |
| 2 | **Lê Thị Mai Hồng** | 2351050049 | Database, Back-end Website | 📧 lethimaihong05s@gmail.com |
| 3 | **Bùi Thiên Hương Thảo** | 2351050165 | Back-end Website, Front-end Extension + Website | 📧 2351050165thao@ou.edu.vn |

Mục đích liên hệ: Nếu có bất kỳ câu hỏi nào về dự án, báo cáo lỗi hoặc muốn thảo luận về mã nguồn, vui lòng liên hệ trực tiếp qua email của trưởng nhóm.
