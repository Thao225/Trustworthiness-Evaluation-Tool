import React from "react";
import { useProductsContext } from "../hooks/ProductsContext";
import "../styles/MiddleColumn.css";

export default function MiddleColumn() {
  const { currentProduct } = useProductsContext();

  if (!currentProduct) {
    return (
      <main className="middle">
        <div className="card">
          <h3>Thông tin sản phẩm</h3>
          <p>Chưa có dữ liệu. Vui lòng nhập URL để xem chi tiết.</p>
        </div>
      </main>
    );
  }

  const data = currentProduct;
  const imageSrc = data.ProductUrl;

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

        <div className="product-top">
          {imageSrc && <img src={imageSrc} alt="Ảnh sản phẩm" className="product-img" />}
          <h4 className="product-name">
            {data.name || "Không có tên sản phẩm"} <br/>
            <div>
              <strong>Nền tảng:</strong> {data.platform || "Không rõ"}
            </div>
          </h4>
        </div>

        <div className="info-grid">
          <div className="info-item">
            <strong>Cửa hàng</strong>
            <span>{data.tenShop || "Không có"}</span>
          </div>
          <div className="info-item">
            <strong>Tổng lượt bán</strong>
            <span>{data.luotBan ?? "Không rõ"}</span>
          </div>
          <div className="info-item">
            <strong>Số lượt đánh giá</strong>
            <span>{data.luotDanhGia ?? "Không có"}</span>
          </div>
          <div className="info-item">
            <strong>Trung bình sao đánh giá</strong>
            <span>{data.AvgReview ?? "Không rõ"}</span>
          </div>
          <div className="info-item">
            <strong>Tỷ lệ vận chuyển</strong>
            <span>{data.tilevanchuyen ?? "Không rõ"}</span>
          </div>
          <div className="info-item">
            <strong>Tỷ lệ phản hồi</strong>
            <span>{data.tilephanhoi ?? "Không rõ"}</span>
          </div>
        </div>
      </div>
    </main>
  );
}
