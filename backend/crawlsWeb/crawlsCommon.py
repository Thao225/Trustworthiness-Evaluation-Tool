import re


def get_text(page, selector):
    if not selector:
        return None
    try:
        return page.locator(selector).first.inner_text().strip()
    except:
        return None


def get_price(text):
    """Chuyển giá tiền (chuỗi) sang dạng số"""
    if not text:
        return None
    try:
        digits = re.sub(r"[^0-9]", "", text)
        return float(digits) if digits else None
    except:
        return None


def get_number(text):
    """Chuyển chuỗi có K / M sang số"""
    if not text:
        return None
    text = text.lower().replace(",", "")
    try:
        if "k" in text:
            return float(re.sub(r"[^0-9.]", "", text)) * 1000
        if "m" in text:
            return float(re.sub(r"[^0-9.]", "", text)) * 1_000_000
        return float(re.sub(r"[^0-9.]", "", text))
    except:
        return None

def get_image(page, selector):
    try:
        element = page.query_selector(selector)
        if element:
            src = element.get_attribute("src")
            return src
    except Exception as e:
        return None
# ===================== REVIEWS  =====================

def extract_reviews(page, review_item_selector, star_selector, comment_selector, image_selector=None):
    reviews = []
    try:
        review_elements = page.query_selector_all(review_item_selector)
        for item in review_elements:
            review = {}

            #  Số sao
            try:
                review["star"] = item.query_selector(star_selector).inner_text().strip()
            except:
                review["star"] = None

            #Nội dung bình luận
            try:
                review["comment"] = item.query_selector(comment_selector).inner_text().strip()
            except:
                review["comment"] = None

            # Ảnh trong đánh giá (nếu có)
            if image_selector:
                try:
                    imgs = item.query_selector_all(image_selector)
                    review["images"] = [img.get_attribute("src") for img in imgs if img.get_attribute("src")]
                except:
                    review["images"] = []
            else:
                review["images"] = []

            reviews.append(review)

    except Exception as e:
        print("Lỗi khi lấy review:", e)

    return reviews

