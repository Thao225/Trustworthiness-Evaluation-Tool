import React from "react";
import { useProductsContext } from "../hooks/ProductsContext.jsx";
import "../styles/History.css";

export default function History() {
  const { history, clearAll, removeItem } = useProductsContext();

  return (
    <div className="history-page">
      <div className="history-header">
        <h2>Lịch sử phân tích</h2>
        {history.length > 0 && (
          <button onClick={clearAll} className="clear-btn">
            Xóa toàn bộ
          </button>
        )}
      </div>

      <div className="history-list card">
        {history.length === 0 ? (
          <p>Chưa có sản phẩm nào được phân tích.</p>
        ) : (
          history.map((item, index) => {
            const trustScore = item.aiResult?.trust_score ?? 0;
            return (
              <div key={index} className="history-item">
                <img src={item.ProductUrl} alt={item.name} width="80" />
                <div className="info">
                  <h4>{item.name}</h4>
                  <p>Giá: {item.priceCurrent || "Không rõ"}</p>
                  <p>
                    {item.AvgReview || "?"}/5 • {item.luotDanhGia || 0} đánh giá
                  </p>
                  <p>Độ tin cậy: {trustScore}/100</p>
                  <small>{item.tenShop || "Không có tên shop"}</small>
                </div>
                <button
                  onClick={() => removeItem(index)}
                  className="delete-btn"
                >
                  Xóa
                </button>
              </div>
            );
          })
        )}
      </div>
    </div>
  );
}
