import re

def get_text(page, selector):
    if not selector:
        return None
    try:
        el = page.query_selector(selector)
        return el.inner_text().strip() if el else None
    except:
        return None


def get_all_text(page, selector):
    texts = []
    if not selector:
        return texts
    try:
        for e in page.query_selector_all(selector):
            txt = e.inner_text().strip()
            if txt:
                texts.append(txt)
    except:
        pass
    return texts


def get_image(page, selector):
    if not selector:
        return None
    try:
        el = page.query_selector(selector)
        if el:
            return el.get_attribute("src") or el.get_attribute("data-src")
    except:
        return None
    return None


def get_number(text):
    if not text:
        return None
    text = text.replace(".", "").replace(",", "")
    match = re.search(r"\d+", text)
    return int(match.group(0)) if match else None

def get_float(text):
    if not text:
        return None
    text = text.replace(",", ".")
    match = re.search(r"\d+(\.\d+)?", text)
    return float(match.group(0)) if match else None

def get_price(text):
    if not text:
        return None
    try:
        return int(re.sub(r"[^\d]", "", text)) if re.search(r"\d", text) else None
    except:
        return None



def parse_sold(text):
    if not text:
        return None
    try:
        match = re.search(r"([\d.,]+)\s*([KMBkmb]?)", text)
        if not match:
            return get_number(text)
        number = float(match.group(1).replace(",", ""))
        suffix = match.group(2).upper()
        if suffix == "K":
            number *= 1000
        elif suffix == "M":
            number *= 1000000
        elif suffix == "B":
            number *= 1000000000
        return int(round(number))
    except:
        return None


# ✅ HÀM LẤY REVIEW KHÔNG BAO GIỜ TIMEOUT
def extract_reviews(page, selectors, scroll_times=5):
    """
    Lấy review từ trang web (TikTok, Tiki,...)
    page: Playwright page object
    selectors: dict chứa selector của từng phần (reviewBlock, reviewContent, reviewStars, reviewImages)
    scroll_times: số lần scroll để load review
    """
    reviews = []

    # Scroll để load review (nếu lazy load)
    for _ in range(scroll_times):
        page.evaluate("window.scrollBy(0, document.body.scrollHeight)")
        page.wait_for_timeout(2000)

    # Lấy tất cả block review
    review_blocks = page.query_selector_all(selectors.get("reviewBlock", ""))
    print(f"🔍 Tìm thấy {len(review_blocks)} review")

    for block in review_blocks:
        review = {}

        # Star
        review["star"] = None
        try:
            star_selector = selectors.get("reviewStars")
            if star_selector:
                stars = block.query_selector_all(star_selector)
                review["star"] = len(stars) if stars else None
        except:
            pass

        # Comment
        review["comment"] = None
        try:
            content_selector = selectors.get("reviewContent")
            if content_selector:
                content_el = block.query_selector(content_selector)
                review["comment"] = content_el.inner_text().strip() if content_el else None
        except:
            pass

        # Images
        review["images"] = []
        try:
            img_selector = selectors.get("reviewImages")
            if img_selector:
                imgs = block.query_selector_all(img_selector)
                for img in imgs:
                    src = img.get_attribute("src") or img.get_attribute("data-src")
                    if src:
                        review["images"].append(src)
        except:
            pass

        reviews.append(review)

    return reviews

def sanitize_for_ai(data):
    """Chuyển các giá trị rỗng/None giữ nguyên None (không thành 0)"""
    if isinstance(data, dict):
        return {k: sanitize_for_ai(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [sanitize_for_ai(i) for i in data]
    elif data in [0, 0.0, ""]:
        return None
    else:
        return data

