#File này để lưu dữ liệu từ AI lên database
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="???",
        database="productdb"
    )

def save_data(result):
    conn = get_db_connection()
    cursor=conn.cursor()

    try:
        data_pro=result.get("data",{})
        ai_result=result.get("ai_result",{})

        # Ép ProductUrl luôn thành string
        product_url_value = data_pro.get("ProductUrl")
        if isinstance(product_url_value, list):
            # Nếu là list
            if len(product_url_value) == 1:
                product_url_value = product_url_value[0]  # chỉ lấy link duy nhất
            else:
                product_url_value = ", ".join(product_url_value)
        elif product_url_value is None:
            product_url_value = ""


        sql_product = """
                            INSERT INTO product (ProductName, ProductImage, CurrentPrice, OriginalPrice, Sold, ProductRating, NumberOfReviews, url)
                            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                        """
        # values_product = (data.name, data.ProductUrl, data.priceCurrent, data.priceOrigin,data.luotBan,data.AvgReview,data.luotDanhGia, data.url)   # Nhớ import đối tượng data
        values_product = (
            data_pro.get("name"),
            product_url_value,
            data_pro.get("priceCurrent"),
            data_pro.get("priceOrigin"),
            data_pro.get("luotBan"),
            data_pro.get("AvgReview"),
            data_pro.get("luotDanhGia"),
            data_pro.get("url")
        )
        cursor.execute(sql_product, values_product)
        product_id = cursor.lastrowid
        sql_trustscore = """
                            INSERT INTO trust_score (score, Product_id_ts)
                            VALUES (%s, %s)
                        """
        values_trustscore = (
            ai_result.get("trust_score"),
            product_id
        )
        cursor.execute(sql_trustscore, values_trustscore)

        # Nạp vào bảng analyzed_data
        sql_analyzed_data = """
                            INSERT INTO analyzed_data (Content, CreationDate, Product_id_ad)
                            VALUES (%s, %s, %s)
                        """
        values_analyzed_data = (
            ai_result.get("content"),
            ai_result.get("CreationDate"),
            product_id
        )
        cursor.execute(sql_analyzed_data, values_analyzed_data)
        conn.commit()
        print(f"DỮ LIỆU ĐÃ ĐƯỢC LƯU THÀNH CÔNG CHO ProductID = {product_id}")

    except Exception as e:
        conn.rollback()
        print("!!!CÓ LỖI KHI LƯU DỮ LIỆU:", e)

    finally:
        cursor.close()
        conn.close()