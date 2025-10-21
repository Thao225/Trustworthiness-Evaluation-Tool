import React from "react";
import { useProductsContext } from "../hooks/ProductsContext";
import "../styles/MiddleColumn.css";

export default function MiddleColumn() {
  const { currentProduct } = useProductsContext();

  // Nếu chưa có sản phẩm thì hiện thông báo
  if (!currentProduct) {
    return (
      <main className="middle">
        <div className="card">
          <h3>Thông tin sản phẩm</h3>
          <p>Chưa có dữ liệu. Vui lòng nhập URL và crawl để xem chi tiết.</p>
        </div>
      </main>
    );
  }

  const data = currentProduct;

  return (
    <main className="middle">
      <div className="card">
        <div className="section-header">
          <h3>Thông tin sản phẩm</h3>
          {data.url && (
            <a href={data.url} target="_blank" rel="noreferrer">
              Xem trang sản phẩm
            </a>
          )}
        </div>

        <ul className="list">
          <li>
            <strong>Tên sản phẩm:</strong> <span>{data.name || "Không có"}</span>
          </li>
          <li>
            <strong>Giá:</strong>{" "}
            <span>{data.price ? `${data.price} ₫` : "Không có"}</span>
          </li>
          <li>
            <strong>Cửa hàng:</strong>{" "}
            <span>{data.seller || "Không có"}</span>
          </li>
          <li>
            <strong>Nền tảng:</strong>{" "}
            <span>{data.platform || "Không rõ"}</span>
          </li>
          {data.tilevanchuyen && (
            <li>
              <strong>Tỷ lệ vận chuyển:</strong>{" "}
              <span>{data.tilevanchuyen}</span>
            </li>
          )}
        </ul>

        {data.ProductUrl && (
          <div className="product-images">
            <h4>Hình ảnh sản phẩm</h4>
            <div className="image-grid">
              {(Array.isArray(data.ProductUrl) ? data.ProductUrl : [data.ProductUrl]).map(
                (img, index) => (
                  <img
                    key={index}
                    src={img}
                    alt={`Ảnh ${index + 1}`}
                    width="100"
                    style={{ marginRight: "10px", borderRadius: "8px" }}
                  />
                )
              )}
            </div>
          </div>
        )}

      </div>
    </main>
  );
}
