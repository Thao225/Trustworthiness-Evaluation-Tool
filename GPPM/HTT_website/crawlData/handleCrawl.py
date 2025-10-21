from playwright.sync_api import sync_playwright
from common_selector import *


# from PutData import put_data_product

def tiktok_product(url):
    with sync_playwright() as p:
        data = {}
        data.platform = "tiktok"
        browser = p.chromium.launch(headless=False)  # False để thấy trình duyệt
        page = browser.new_page()
        page.goto(url, timeout=60000)
        page.wait_for_timeout(7000)  # đợi trang tải hoàn tất
        # Lấy ảnh sản phẩm
        try:
            link_product_img = page.locator(selectorsTiktok.url_ProdImg).first
            url_ProdImg = link_product_img.get_attribute("src")
        except:
            url_ProdImg = None
        data.productIamge = url_ProdImg
        # Lấy tên sản phẩm
        try:
            title = page.locator(selectorsTiktok.name).first.inner_text()
        except:
            title = "Không lấy được tên sản phẩm"
        data.name = title
        # Lấy giá hiện tại
        try:
            current_price_text = page.locator(selectorsTiktok.current_price).first.inner_text()
            current_price = ''.join(filter(str.isdigit, current_price_text))
            current_price = float(current_price)
        except:
            current_price = None
        data.priceCurrent = current_price
        # Lấy giá gốc
        try:
            original_price_text = page.locator(selectorsTiktok.original_price).first.inner_text()
            original_price = ''.join(filter(str.isdigit, original_price_text))
            original_price = float(original_price)
        except:
            original_price = None
        data.priceOrigin = original_price
        # Lấy tên cửa hàng
        try:
            text = page.locator(selectorsTiktok.shop_name).first.inner_text()
            shop_name = text.split("Sold by ")[1]
        except:
            shop_name = None
        data.tenShop = shop_name
        # Lấy lượt bán
        try:
            text_sold_number = page.locator(selectorsTiktok.text_sold).first.inner_text()
            text_sold = text_sold_number.replace("sold", "").strip()
            if "K" in text_sold:
                text_sold = float(text_sold.lower().replace("k", "")) * 1000
            else:
                text_sold = float(text_sold)
        except:
            text_sold = None
        data.luotBan = text_sold
        # Lấy số lượt đánh giá
        try:
            text_review_number = page.locator(selectorsTiktok.text_review_number).first.inner_text()
            if "K" in text_review_number:
                text_review_number = float(text_review_number.lower().replace("k", "")) * 1000
            else:
                text_review_number = float(text_review_number)
        except:
            text_review_number = None
        data.luotDanhGia = text_review_number
        # Lấy số sao của sản phẩm
        try:
            star_of_product = page.locator(selectorsTiktok.star_of_product).first.inner_text()
            star_of_product = float(star_of_product)
        except:
            star_of_product = None
        data.AvgReview = text_review_number
        # Phần đánh giá sản phẩm
        # Cuộn xuống để TikTok load thêm đánh giá
        for _ in range(3):
            page.mouse.wheel(0, 3000)
            page.wait_for_timeout(2000)

        reviews = []

        # Lấy tất cả các khối review
        review_blocks = page.locator(selectorsTiktok.review_blocks).all()

        for review in review_blocks:
            try:
                # Nội dung đánh giá
                try:
                    content = review.locator(selectorsTiktok.contentReview).first.inner_text()
                    content = content.replace("... View more", "").strip()
                except:
                    content = review.inner_text().strip()

                # Số sao (đếm số icon sao trong class rating)
                try:
                    star_count = review.locator(selectorsTiktok.star_count).count()
                except:
                    star_count = 0

                # Hình ảnh trong review
                img_urls = []
                try:
                    img_elements = review.locator(selectorsTiktok.img_elements)
                    count = img_elements.count()
                    for i in range(count):
                        element = img_elements.nth(i)
                        src = element.get_attribute("src") or element.get_attribute("data-src")
                        if src and src not in img_urls:
                            img_urls.append(src)
                except Exception as e:
                    print("Lỗi khi lấy ảnh:", e)

                # Thêm vào danh sách reviews
                reviews.append({
                    "stars": star_count,
                    "comment": content,
                    "images": img_urls
                })

            except Exception as e:
                print("Lỗi khi đọc review:", e)

        # Gán vào data
        data.reviews = reviews

        # Lấy độ tin cậy cửa hàng: thời gian vận chuyển và phản hồi
        # Do 2 số này chung 1 tên class nên ta bỏ vào mảng
        try:
            Percentage_text = page.locator("div.tux-web-canary.H4-Semibold").all()
            percent = []
            for p in Percentage_text:
                p_text = p.inner_text().strip()
                num_percent = ''.join(filter(str.isdigit, p_text))
                if num_percent:
                    percent.append(num_percent)
        except Exception as e:
            print("Lỗi: ", e)

        # Thời gian vận chuyển
        try:
            time_transfer_text = page.locator("div.tux-web-canary.title-vLeV5w.P3-Regular").first.inner_text()
            time_transfer = ''.join(filter(str.isdigit, time_transfer_text))
        except:
            time_transfer = None
        data.timeTransfer = time_transfer
        browser.close()
        return data
