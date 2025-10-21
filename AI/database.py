#File này để lưu dữ liệu từ AI lên database
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Admin@123",
        database="productdb"
    )

def save_data(data,result):
    conn = get_db_connection()
    cursor=conn.cursor()

    try:
        # ----- Phải nạp vào bảng product trước thì mới có được ProductID
        sql_product = """
                            INSERT INTO product (ProductName, ProductImage, CurrentPrice, OriginalPrice, Sold, ProductRating, NumberOfReviews, url)
                            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                        """
        # values_product = (data.name, data.ProductUrl, data.priceCurrent, data.priceOrigin,data.luotBan,data.AvgReview,data.luotDanhGia, data.url)   # Nhớ import đối tượng data
        values_product = (
            data.get("name"),
            data.get("ProductUrl"),
            data.get("priceCurrent"),
            data.get("priceOrigin"),
            data.get("luotBan"),
            data.get("AvgReview"),
            data.get("luotDanhGia"),
            data.get("url")
        )
        cursor.execute(sql_product, values_product)
        # Lấy ProductID vừa tạo
        product_id = cursor.lastrowid

        # Nạp vào bảng độ tin cậy
        sql_trustscore = """
                            INSERT INTO trust_score (score, Product_id_ts)
                            VALUES (%s, %s)
                        """
        values_trustscore = (
            result.get("trust_score"),
            product_id
        )
        cursor.execute(sql_trustscore, values_trustscore)

        # Nạp vào bảng dữ liệu của AI
        sql_analyzed_data = """
                            INSERT INTO analyzed_data (Content, CreationDate, Product_id_ad)
                            VALUES (%s, %s, %s)
                        """
        values_analyzed_data = (
            result.get("content"),
            result.get("CreationDate"),
            product_id
        )
        cursor.execute(sql_analyzed_data, values_analyzed_data)
        conn.commit()
        print(f"Dữ liệu đã được lưu thành công cho ProductID = {product_id}")

    except Exception as e:
        conn.rollback()
        print("Có lỗi khi lưu dữ liệu:",e)

    finally:
        cursor.close()
        conn.close()