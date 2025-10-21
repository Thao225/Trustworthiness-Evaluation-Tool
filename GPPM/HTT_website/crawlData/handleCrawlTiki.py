from playwright.sync_api import sync_playwright


def tiki_product(url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # False để thấy trình duyệt
        page = browser.new_page()
        page.goto(url, timeout=60000)
        page.wait_for_timeout(7000)  # đợi trang tải hoàn tất

        # Lấy ảnh sản phẩm
        try:
            link_product_img = page.locator("div.image-frame picture source").first.get_attribute("srcset")
        except:
            link_product_img = None

        # Lấy tên sản phẩm
        try:
            title = page.locator("h1").first.inner_text()
        except:
            title = "Không lấy được tên sản phẩm"

        # Lấy mô tả dữ liêu
        try:
            description_block = page.locator("div.sc-f5219d7f-0.haxTPb > p").all()
            description = "\n".join([
                p.inner_text().strip()
                for p in description_block
                if p.inner_text().strip() != ""
            ])
        except:
            description = None

        # Lấy giá hiện tại
        try:
            current_price_text = page.locator("div[class*='current-']").first.inner_text()
            current_price = ''.join(filter(str.isdigit, current_price_text))
        except:
            current_price = None

        # Lấy giá gốc
        try:
            original_price_text = page.locator("div[class*='original-'] del").first.inner_text()
            original_price = ''.join(filter(str.isdigit, original_price_text))
        except:
            original_price = None

        # Lấy tên cửa hàng
        try:
            shop_name = page.locator("div.sc-71dfba1f-0.kjrAcw > a > span").first.inner_text()
        except:
            shop_name = None

        # Lượt bán
        try:
            text_sold = page.locator("div.sc-1a46a934-3.geGARt").first.inner_text()
            sold = ''.join(filter(str.isdigit, text_sold))
        except:
            sold = None

        # Lươt đánh giá shop
        try:
            text_review_number = page.locator("div.sub-title").first.inner_text().lower()
            # Lọc chỉ giữ số, dấu phẩy hoặc chấm
            raw = ''.join(ch for ch in text_review_number if ch.isdigit() or ch in ',.')
            raw = raw.replace(',', '.')  # thay dấu phẩy thành chấm
            review_number = float(raw)  # ép sang số thực

            if "tr" in text_review_number:
                review_number *= 1000000
            elif "k" in text_review_number:
                review_number *= 1000

            review_number = int(review_number)  # làm tròn về int nếu muốn
        except Exception as e:
            review_number = None

        # Số sao của shop
        try:
            star_of_shop = page.locator("div.title span").first.inner_text()
        except:
            star_of_shop = None

        # Số sao sản phẩm
        try:
            star_of_product = page.locator("div.review-rating__point").first.inner_text()
        except:
            star_of_product = None

        # Số lượt đánh giá
        try:
            luot_danh_gia = page.locator("div.review-rating__total").first.inner_text()
        except:
            luot_danh_gia = None

        # Phần đánh giá sản phẩm : nội dung, hình ảnh
        for _ in range(12):
            page.mouse.wheel(0, 4000)  # delta_y dương nghĩa là cuộn xuống
            page.wait_for_timeout(2500)  # dừng chương trình 2.5s để kịp load dữ liệu
        # Gom các khối cmt
        cmt_blocks = page.locator("div.sc-4b1322bd-5.hcsJQG.review-comment").all()
        cmts = []
        for cmt in cmt_blocks:
            try:
                # Lấy nội dung
                try:
                    cmt_content = cmt.locator("div.review-comment__content").inner_text()
                    if not cmt_content or cmt_content.strip() == "":
                        cmt_content = "Không có nội dung đánh giá"
                except:
                    cmt_content = None

                cmts.append({
                    "Nội dung cmt": cmt_content,
                })

            except Exception as e:
                print("Lỗi:", e)

        print("Link sản phẩm: ", url)
        print("Ảnh sản phẩm: ", link_product_img)
        print("Tên sản phẩm:", title)
        print("Mô tả sản phẩm: ", len(description_block))
        print("Giá hiện tại:", current_price)
        print("Giá gốc:", original_price)
        print("Tên cửa hàng:", shop_name)
        print("Lượt bán:", sold)
        print("Lượt đánh giá của shop:", review_number)
        print("Số sao của shop:", star_of_shop)
        print("Số sao của sản phẩm:", star_of_product)
        print("Lượt đánh giá sản phẩm:", luot_danh_gia)
        print(f"Đã lấy {len(cmts)} đánh giá:")
        for c in cmts[:5]:  # in thử 5 cái đầu
            print("\n---")
            print("Nội dung cmt: ", c["Nội dung cmt"])
        browser.close()


tiki_product(
    "https://tiki.vn/mascara-chuot-cong-dai-day-mi-tu-nhien-mude-inspire-skinny-curling-mascara-3ml-p274814854.html?spid=274815181")
