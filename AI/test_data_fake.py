import requests

data = {
    "platform": "TikTok Shop",
    "product_link": "https://vt.tiktok.com/ZSHvJPXBsNMSw-OwDMV/",
    "product_image": "https://p16-oec-sg.ibyteimg.com/tos-alisg-i-aphluv4xwc-sg/6ad23fe1e2c942b99627b3ab87683371~tplv-aphluv4xwc-resize-webp:800:800.webp?dr=15584&t=555f072d&ps=933b5bde&shp=6ce186a1&shcp=e1be8f53&idc=my2&from=1826719393",
    "product_name": "PERFECT DIARY PHẤN PHỦ NẮP VÀNG KIỀM DẦU MỎNG NHẸ,7g phấn phủ",
    "original_price": 472000.0,
    "current_price": 219000.0,
    "total_reviews": 9600,
    "total_sales": 155200,
    "average_rating": 4.8,
    "shop_name": "Perfectdiary.vn",
    "shop_review_count": 9600,
    "shop_rating": None,
    "response_rate": "100%",
    "shipping_rate": "81%",
    "years_active": None,
    "followers": None,
    "authentic": None,
    "comments": [
        {
            "star": 5,
            "comment": "Hộp nhìn đẹp, mình mua tone 2 nhưng ko phải quá trắng sáng đâu ạ. Mỏng nhẹ rất thích hợp",
            "images": [
                "https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/ee9684b5ba3b43b0af79c0415e303e93~tplv-o3syd03w52-resize-jpeg:350:350.jpeg",
                "https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/7045af811abd403c9d9f6af7ac4e44f3~tplv-o3syd03w52-resize-jpeg:350:350.jpeg"
            ]
        },
        {
            "star": 5,
            "comment": "Dùng thích vch sợ màu 02 sáng mà dùng tự nhiên lắm nhaaa",
            "images": [
                "https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/fb088b91fcd34bee81ddf07908217ac3~tplv-o3syd03w52-resize-jpeg:350:350.jpeg",
                "https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/b44829e1a5184df9961038b901b706b4~tplv-o3syd03w52-resize-jpeg:350:350.jpeg"
            ]
        },
        {
            "star": 5,
            "comment": "Hàng QT nên giao hàng hơi lâu. Nhận đc sp ưng lắm. Shop gói hàng chắc chắn, có bọc chống sốc. Tặng thêm kẹp tóc và hộp quà xinh.",
            "images": [
                "https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/be224bf990854805a5a09a48e228678f~tplv-o3syd03w52-resize-jpeg:350:350.jpeg",
                "https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/5651cd22aba24e99bf0eb4c74838bc1c~tplv-o3syd03w52-resize-jpeg:350:350.jpeg"
            ]
        },
        {
            "star": 5,
            "comment": "Kiềm dầu tốt, đi học đeo khẩu trang thì kiềm dầu cỡ 2-3 tiếng là hơi đổ nhẹ, mịn da nên mua nha. Mình mua lần 2 rồi 🫶🏻",
            "images": [
                "https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/a91badce8aff4c128bab09653192e176~tplv-o3syd03w52-resize-jpeg:350:350.jpeg",
                "https://p16-oec-va.ibyteimg.com/tos-maliva-i-dx0w9n1ysr-us/e651a46901604e0e9c0439f74e9006aa~tplv-o3syd03w52-resize-jpeg:350:350.jpeg"
            ]
        }
    ]
}
response=requests.post("http://127.0.0.1:5000/analyze", json=data)
print(response.json())