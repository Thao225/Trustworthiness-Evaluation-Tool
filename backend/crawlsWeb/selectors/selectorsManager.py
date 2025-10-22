from .selectorsTiktok import selectorsTiktok
from .selectorsTiki import selectorsTiki
# from crawlsWeb.selectors.selectorsLazada import selectorsLazada

def get_selectors(url: str):
    """Tự động nhận dạng nền tảng theo URL"""
    if "tiktok.com" in url:
        return selectorsTiktok
    elif "tiki.vn" in url:
        return selectorsTiki
    # elif "lazada.vn" in url:
    #     return selectorsLazada
    else:
        raise ValueError("Không xác định được nền tảng từ URL")
