import re

def get_text(page, selector):
    if not selector:
        return None
    try:
        el = page.query_selector(selector)
        return el.inner_text().strip() if el else None
    except:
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
        if suffix == "K": number *= 1000
        elif suffix == "M": number *= 1000000
        elif suffix == "B": number *= 1000000000
        return int(round(number))
    except:
        return None

def get_image(page, selector):
    if not selector:
        return None
    try:
        el = page.query_selector(selector)
        if not el:
            return None
        src = el.get_attribute("src") or el.get_attribute("data-src")
        if src:
            return src
        style = el.get_attribute("style")
        if style and "url(" in style:
            start = style.find('url("') + len('url("')
            end = style.find('")', start)
            return style[start:end]
    except Exception as e:
        print("Lỗi khi lấy ảnh:", e)
    return None

def sanitize_for_ai(data):
    if isinstance(data, dict):
        return {k: sanitize_for_ai(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [sanitize_for_ai(i) for i in data]
    elif data in [0, 0.0, ""]:
        return None
    else:
        return data

def get_label(page, selector):
    if not selector:
        return None
    try:
        el = page.query_selector(selector)
        if el:
            return "Mall"
    except Exception as e:
        print("Lỗi khi kiểm tra label:", e)
    return None

def get_reviews(page, selReviewItem, selStar, selComment=None, selImage=None):
    if not selReviewItem or not selStar:
        return []

    try:
        review_blocks = page.query_selector_all(selReviewItem)
    except Exception as e:
        print("Lỗi khi lấy review block:", e)
        return []

    if not review_blocks:
        print("Không tìm thấy review block")
        return []

    reviews = []

    for i, block in enumerate(review_blocks):
        review = {"stars": 0, "comment": None, "img": None}

        try:
            stars = block.query_selector_all(selStar)
            review["stars"] = len(stars)
        except Exception as e:
            print(f" Lỗi khi lấy star ở review {i+1}: {e}")

        if selComment:
            try:
                comment_el = block.query_selector(selComment)
                if comment_el:
                    text = comment_el.inner_text().strip()
                    if text:
                        review["comment"] = text
            except Exception as e:
                print(f" Lỗi khi lấy comment ở review {i+1}: {e}")

        if selImage:
            try:
                img_els = block.query_selector_all(selImage)
                for e in img_els:
                    style = e.get_attribute("style") or ""
                    if "url(" in style:
                        start = style.find('url("') + 5
                        end = style.find('")', start)
                        review["img"] = style[start:end]
                        break
                    else:
                        src = e.get_attribute("src") or e.get_attribute("data-src")
                        if src:
                            review["img"] = src.strip()
                            break
            except Exception as e:
                print(f"⚠️ Lỗi khi lấy ảnh ở review {i+1}: {e}")

        if review["stars"] > 0 or review["comment"] or review["img"]:
            reviews.append(review)

    return reviews


def extract_reviews(page, selectors):

    print(" Đang lấy các review đang hiển thị...")

    selReviewItem = selectors.get("reviewBlock")
    selStar = selectors.get("reviewStars")
    selComment = selectors.get("reviewContent")
    selImage = selectors.get("reviewImages")

    reviews = get_reviews(page, selReviewItem, selStar, selComment, selImage)
    print(f"Đã lấy được {len(reviews)} review(s) hiện có trên trang.")

    return reviews

