import React from "react";
import { useProductsContext } from "../hooks/ProductsContext";
import "../styles/MiddleColumn.css";

export default function MiddleColumn() {
  const { currentProduct, loading, statusMessage } = useProductsContext();

  return (
    <main className="middle">
      {loading ? (
        <div className="loading-section card">
          <img src="/img/loading.gif" alt="Loading..." className="loading-gif"/>
          <p>{statusMessage || "Đang xử lý dữ liệu..."}</p>
        </div>
      ) : currentProduct ? (
        <div className="card">
          <div className="section-header">
            <h3>Thông tin sản phẩm</h3>
            {currentProduct.url && (
              <a href={currentProduct.url} target="_blank" rel="noreferrer"> Xem trang sản phẩm</a>
            )}
          </div>

          <div className="product-top">
            {currentProduct.ProductUrl && (
              <img
                src={currentProduct.ProductUrl}
                alt="Ảnh sản phẩm"
                className="product-img"
              />
            )}
            <h4 className="product-name">
              {currentProduct.name || "Không có tên sản phẩm"}
              <br />
              <div>
                <strong>Nền tảng:</strong>{" "}
                {currentProduct.platform || "Không rõ"}
              </div>
            </h4>
          </div>

          <div className="info-grid">
            <div className="info-item">
              <strong>Cửa hàng</strong>
              <span>{currentProduct.tenShop || "Không có"}</span>
            </div>
            <div className="info-item">
              <strong>Tổng lượt bán</strong>
              <span>{currentProduct.luotBan ?? "Không rõ"}</span>
            </div>
            <div className="info-item">
              <strong>Số lượt đánh giá</strong>
              <span>{currentProduct.luotDanhGia ?? "Không có"}</span>
            </div>
            <div className="info-item">
              <strong>Trung bình sao đánh giá</strong>
              <span>{currentProduct.AvgReview ?? "Không rõ"}</span>
            </div>
            <div className="info-item">
              <strong>Tỷ lệ vận chuyển</strong>
              <span>{currentProduct.tilevanchuyen ?? "Không rõ"}</span>
            </div>
            <div className="info-item">
              <strong>Tỷ lệ phản hồi</strong>
              <span>{currentProduct.tilephanhoi ?? "Không rõ"}</span>
            </div>
          </div>
        </div>
      ) : (
        <div className="card">
          <h3>Hướng dẫn sử dụng phần mềm</h3>
          <ol>
            <li>
              Vào trang chính của sản phẩm bạn muốn đánh giá độ tin cậy. (Trang
              bao gồm tên sản phẩm, giá, đánh giá, mô tả,…)
            </li>
            <li>
              Sao chép (Copy) liên kết sản phẩm, sau đó quay lại trang web.
            </li>
            <li>Dán (Paste) liên kết sản phẩm vào ô nhập URL ở đầu trang.</li>
            <li>
              Nhấn nút <b>“Phân tích”</b> và chờ khoảng 1–2 phút để nhận kết
              quả.
            </li>
          </ol>
        </div>
      )}
    </main>
  );
}
