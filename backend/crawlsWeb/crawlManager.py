from playwright.sync_api import sync_playwright
from .selectors.selectorsManager import get_selectors
from ai.aiGemini import analyze_product
from .crawlsCommon import (
    get_text, get_price, get_number, get_float,
    parse_sold, get_image, extract_reviews, sanitize_for_ai,get_label
)

def simulate_scroll(page, times=10, delay=2000):
    for _ in range(times):
        page.evaluate("window.scrollBy(0, document.body.scrollHeight)")
        page.wait_for_timeout(delay)

def safe_get_text(page, selector):
    if selector:
        return get_text(page, selector)
    return None

def safe_get_number(page, selector):
    if selector:
        return get_number(get_text(page, selector))
    return None

def crawl_by_platform(url: str):
    selectors = get_selectors(url)
    platform = selectors.get("platform", "Unknown")
    print("Selectors:", selectors)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=60000)

        if selectors.get("name"):
            try:
                page.wait_for_selector(selectors.get("name"), timeout=10000)
            except:
                print("Không tìm thấy tên sản phẩm trong 10s")

        simulate_scroll(page, times=20, delay=800)

        review_block_selector = selectors.get("reviewBlock")
        if review_block_selector:
            try:
                print("Đang chờ phần review hiển thị...")
                page.wait_for_selector(review_block_selector, timeout=10000)
            except:
                print("Không tìm thấy phần review trong 10s.")

        data = {
            "url": url,
            "platform": platform,
            "name": safe_get_text(page, selectors.get("name")),
            "priceOrigin": get_price(safe_get_text(page, selectors.get("priceOrigin"))),
            "priceCurrent": get_price(safe_get_text(page, selectors.get("priceCurrent"))),
            "luotBan": parse_sold(safe_get_text(page, selectors.get("luotBan"))),
            "luotDanhGia": parse_sold(safe_get_text(page, selectors.get("luotDanhGia"))),
            "AvgReview": get_float(safe_get_text(page, selectors.get("AvgReview"))),
            "tenShop": safe_get_text(page, selectors.get("tenShop")),
            "luotDanhGiaShop": safe_get_number(page, selectors.get("luotDanhGiaShop")),
            "tilephanhoi": safe_get_number(page, selectors.get("tilephanhoi")),
            "nguoitheodoi": safe_get_number(page, selectors.get("nguoitheodoi")),
            "tilevanchuyen": safe_get_number(page, selectors.get("tilevanchuyen")),
            "ProductUrl": get_image(page, selectors.get("ProductUrl")),
            "StarOfShop": get_float(safe_get_text(page, selectors.get("StarOfShop"))),
            "years": safe_get_text(page, selectors.get("years")),
            "lable": get_label(page, "lable"),
            "reviews": extract_reviews(page, selectors)
        }

        print("Dữ liệu chi tiết:")
        for k, v in data.items():
            if k != "reviews":
                print(f"{k}: {v}")
            else:
                print(f"{k}: {len(v)} review(s)")
                for i, r in enumerate(v, 1):
                    print(f"  Review {i}: stars={r['stars']}, comment={r['comment']}, img={r['img']}")

        browser.close()
        return data



def crawl_and_process(url):
    try:
        data = crawl_by_platform(url)
        print("Dữ liệu crawl được:")
        print(data)

        data_for_ai = sanitize_for_ai(data)
        print("Gửi dữ liệu sang AI xử lý...")

        result = analyze_product(data_for_ai)
        print("Kết quả AI:")
        print(result)
        return {"data": data, "ai_result": result}
    except Exception as e:
        print("Lỗi khi crawl và xử lý:", e)
        return {"data": None, "ai_result": None}
