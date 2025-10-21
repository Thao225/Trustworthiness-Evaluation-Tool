import mysql.connector


# ========================= Kết nối My SQL ========================
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Admin@123",
        database="productdb"
    )


# ========================= Đẩy dữ liệu lên My SQL ==============

def put_data_product(title, url_ProdImg, current_price, original_price, text_sold, star_of_product, text_review_number,
                     url):
    db = connect_db()
    cursor = db.cursor()

    # Thêm vào bảng product
    sql_product = """
                INSERT INTO product (ProductName, ProductImage, CurrentPrice, OriginalPrice, Sold, ProductRating, NumberOfReviews, url)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
    values_product = (title, url_ProdImg, current_price, original_price, text_sold, star_of_product, text_review_number,
                      url)
    print("VALUES OF PRODUCT:", values_product)
    cursor.execute(sql_product, values_product)
    print(f"Đã thêm sản phẩm: {title}")

    # Lấy ProductID vừa tạo
    product_id = cursor.lastrowid
    print(product_id)

    db.commit()
    cursor.close()
    db.close()
