from playwright.sync_api import sync_playwright
from PutData import put_data_product

#================= Crawl dữ liêu ========================

def tiktok_product(url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # False để thấy trình duyệt
        page = browser.new_page()
        page.goto(url, timeout=60000)
        page.wait_for_timeout(7000)  # đợi trang tải hoàn tất


        #Lấy ảnh sản phẩm
        try:
            link_product_img=page.locator(
                "div.item-ACAGi1 img").first
            url_ProdImg=link_product_img.get_attribute("src")
        except:
            url_ProdImg = None


        # Lấy tên sản phẩm
        try:
            title = page.locator("h1").first.inner_text()
        except:
            title = "Không lấy được tên sản phẩm"

        # Lấy giá hiện tại
        try:
            current_price_text = page.locator("div.price-w1xvrw span").first.inner_text()
            current_price=''.join(filter(str.isdigit, current_price_text))
            current_price=float(current_price)
        except:
            current_price = None

        # Lấy giá gốc
        try:
            original_price_text = page.locator("div[class*='original-'] span").first.inner_text()
            original_price=''.join(filter(str.isdigit, original_price_text))
            original_price=float(original_price)
        except:
            original_price = None

        # Lấy tên cửa hàng
        try:
            text = page.locator("div.seller-c27aRQ a").first.inner_text()
            shop_name=text.split("Sold by ")[1]
        except:
            shop_name = None

        # Lấy lượt bán
        try:
            text_sold_number = page.locator("div[class*='info__sold-']").first.inner_text()
            text_sold=text_sold_number.replace("sold","").strip()
            if "K" in text_sold:
                text_sold=float(text_sold.lower().replace("k","")) * 1000
            else:
                text_sold=float(text_sold)
        except:
            text_sold = None

        # Lấy số lượt đánh giá
        try:
            text_review_number=page.locator("span.infoRatingCount-lKBiTI").first.inner_text()
            if "K" in text_review_number:
                text_review_number = float(text_review_number.lower().replace("k", "")) * 1000
            else:
                text_review_number = float(text_review_number)
        except:
            text_review_number = None

        #Lấy số sao của sản phẩm
        try:
            star_of_product=page.locator("span.infoRatingScore-jSs6kd").first.inner_text()
            star_of_product=float(star_of_product)
        except:
            star_of_product = None

#Phần đánh giá sản phẩm
        # Cuộn xuống để TikTok load thêm đánh giá
        for _ in range(3):
            page.mouse.wheel(0, 3000) #delta_y dương nghĩa là cuộn xuống
            page.wait_for_timeout(2000) #dừng chương trình 2s để kịp load dữ liệu

        reviews = []

        # Lấy tất cả các khối review
        review_blocks = page.locator("div.review-dpC7Ta").all()

        for review in review_blocks:
            try:
                 # Nội dung đánh giá
                try:
                    content = review.locator("div.review-item-S_JAON").first.inner_text()
                    if "... View more" in content:
                        content=content.replace("... View more","")
                except:
                    # tìm fallback nếu không có class cố định
                    content = review.inner_text()

                # Số sao (đếm số icon sao trong class rating)
                try:
                    star_count = review.locator("div[class*='rating-']").count()
                except:
                    star_count = 0

                # Hình ảnh trong review
                try:
                    img_elements = review.locator("img[class*='review-img-']")
                    count = img_elements.count()  # đếm số ảnh trong khối review
                    img_urls = []
                    for i in range(count):
                        element = img_elements.nth(i)
                     # lấy thuộc tính src hoặc data-src (TikTok hay dùng lazy-load)
                        src = element.get_attribute("src") or element.get_attribute("data-src")
                        if src and src not in img_urls:  # tránh trùng
                            img_urls.append(src)
                except Exception as e:
                    print("Lỗi khi lấy ảnh:", e)
                    img_urls = []

                reviews.append({
                    "Số sao": star_count,
                    "Nội dung": content.strip(),
                    "Ảnh": img_urls
                })

            except Exception as e:
                print("Lỗi khi đọc review:", e)


# Lấy độ tin cậy cửa hàng: thời gian vận chuyển và phản hồi
        #Do 2 số này chung 1 tên class nên ta bỏ vào mảng
        try:
            Percentage_text=page.locator("div.tux-web-canary.H4-Semibold").all()
            percent = []
            for p in Percentage_text:
                p_text=p.inner_text().strip()
                num_percent=''.join(filter(str.isdigit, p_text))
                if num_percent:
                    percent.append(num_percent)
        except Exception as e:
            print("Lỗi: ",e)

        # Thời gian vận chuyển
        try:
            time_transfer_text=page.locator("div.tux-web-canary.title-vLeV5w.P3-Regular").first.inner_text()
            time_transfer=''.join(filter(str.isdigit, time_transfer_text))
        except:
            time_transfer=None


#Lấy các sản phẩm có liên quan ở phần You may also like : tên sản phẩm, giá, lượt bán, số sao
        #Gom các sản phẩm vào 1 mảng
        for _ in range(12):
            page.mouse.wheel(0, 4000) #delta_y dương nghĩa là cuộn xuống
            page.wait_for_timeout(2500) #dừng chương trình 2.5s để kịp load dữ liệu

        product_recommend_blocks = page.locator("div.mb-8").all()

        products_recommend=[]
        for p in product_recommend_blocks:
            try:
                # Lấy tên sản phẩm
                try:
                    tenSP = p.locator("h3.product-title").inner_text()
                except:
                    tenSP = None
                # Lấy số sao
                try:
                    sao_danhgia = p.locator("span.review-rate").inner_text()
                except:
                    sao_danhgia = None
                # Lấy lượt bán
                try:
                    luotban = p.locator("div.sold span.pr-2").inner_text()
                except:
                    luotban = None

                products_recommend.append({
                    "Tên sản phẩm": tenSP,
                    "Số sao": sao_danhgia,
                    "Lượt bán": luotban
                })

            except Exception as e:
                print("Lỗi:",e)




        # print("Link sản phẩm: ",url)
        # print("Ảnh sản phẩm: ",url_ProdImg)
        # print("Tên sản phẩm:", title)
        # print("Giá hiện tại:", current_price)
        # print("Giá gốc:", original_price)
        # print("Tên cửa hàng:", shop_name)
        # print("Lượt bán:", text_sold)
        # print("Lượt đánh giá:", text_review_number)
        # print("Số sao của sản phẩm:",star_of_product)
        # print(f"Phần trăm vận chuyển trong {time_transfer} ngày: {percent[0]} %")
        # print(f"Phần trăm phản hồi của cửa hàng: {percent[1]} %")
        #
        # print(f"✅ Đã lấy {len(reviews)} đánh giá đầu tiên:")
        # for r in reviews[:5]:  # in thử 5 cái đầu
        #     print("\n---")
        #     print("⭐", r["Số sao"])
        #     print("💬", r["Nội dung"])
        #     print("🖼️", len(r["Ảnh"]), "ảnh")
        #     for img in r["Ảnh"]:
        #         print("   📷", img)

        # print(f"✅ Đã lấy {len(products_recommend)} sản phẩm gợi ý:")
        # for p in products_recommend[:5]:  # in thử 5 cái đầu
        #     print("\n---")
        #     print("Tên sản phẩm: ", p["Tên sản phẩm"])
        #     print("Số sao: ", p["Số sao"])
        #     print("Lượt bán: ", p["Lượt bán"])

        put_data_product(title, url_ProdImg, current_price, original_price, text_sold, star_of_product,text_review_number, url)

        browser.close()







tiktok_product("https://vt.tiktok.com/ZSHvJPXBsNMSw-OwDMV/")

