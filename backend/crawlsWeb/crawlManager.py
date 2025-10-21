from playwright.sync_api import sync_playwright
from .selectors.selectorsManager import get_selectors
from .crawlsCommon import ( get_text, get_price, get_number, extract_reviews,get_image)

def crawl_by_platform(url: str):
    """Crawl dữ liệu sản phẩm theo nền tảng"""
    selectors = get_selectors(url)
    platform = selectors.get("platform")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=60000)
        page.wait_for_timeout(7000)

        data = {
            "url": url,
            "platform": platform,
            "name": get_text(page, selectors.get("name")),
            "priceOrigin": get_price(get_text(page, selectors.get("priceOrigin"))),
            "priceCurrent": get_price(get_text(page, selectors.get("priceCurrent"))),
            "luotBan": get_number(get_text(page, selectors.get("luotBan"))),
            "luotDanhGia": get_number(get_text(page, selectors.get("luotDanhGia"))),
            "AvgReview": get_number(get_text(page, selectors.get("AvgReview"))),
            "tenShop": get_text(page, selectors.get("tenShop")),
            "luotDanhGiaShop": get_number(get_text(page, selectors.get("luotDanhGiaShop"))),
            "tilephanhoi": get_number(get_text(page, selectors.get("tilephanhoi"))),
            "nguoitheodoi": get_number(get_text(page, selectors.get("nguoitheodoi"))),
            "tilevanchuyen": get_number(get_text(page, selectors.get("tilevanchuyen"))),
            "ProductUrl": get_image(page, selectors.get("ProductUrl")),
            "StarOfShop": get_number(get_text(page, selectors.get("StarOfShop"))),
            "years": get_text(page, selectors.get("years")),
            "lable": get_text(page, selectors.get("lable")),
            "reviews": extract_reviews(
                page,
                selectors.get("reviewBlock"),
                selectors.get("reviewStars"),
                selectors.get("reviewContent"),
                selectors.get("reviewImages")
            )
        }

        print("Dữ liệu crawl được:")
        print(data)

        browser.close()
        return data
