import React from "react";
import { useProductsContext } from "../hooks/ProductsContext.jsx";
import "../styles/History.css";

export default function History() {
  const { history, clearAll } = useProductsContext();

  let content;

  if (history.length === 0) {
    content = <p>Chưa có sản phẩm nào được phân tích.</p>;
  } else {
    content = history.map((item, index) => {
      const trustScore = item.aiResult?.trust_score ?? 0; // lấy trustScore từ AI
      return (
        <div key={index} className="card history-item">
          <img src={item.ProductUrl} alt={item.name} width="80" />
          <div className="info">
            <h4>{item.name}</h4>
            <p>Giá: {item.priceCurrent || "Không rõ"}</p>
            <p>
              {item.AvgReview || "?"}/5 • {item.luotDanhGia || 0} đánh giá
            </p>
            <p>Trust Score: {trustScore}/100</p>
            <small>{item.tenShop || "Không có tên shop"}</small>
          </div>
        </div>
      );
    });
  }

  return (
    <div className="history-page">
      <div className="history-header">
        <h2>Lịch sử phân tích</h2>
        <button onClick={clearAll} className="clear-btn">
          Xóa toàn bộ
        </button>
      </div>
      <div className="history-list card">{content}</div>
    </div>
  );
}
