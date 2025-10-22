import React from "react";
import { useProductsContext } from "../hooks/ProductsContext";
import ProgressCircle from "./ProgressCircle";
import "../styles/RightColumn.css";

export default function RightColumn() {
  const { currentProduct } = useProductsContext();

  if (!currentProduct || !currentProduct.aiResult) {
    return null; // Không hiển thị nếu không có AI
  }

  const { aiResult } = currentProduct;
  const trustScore = aiResult?.trust_score || 0;
  const notRecommended = 100 - trustScore;
  const content = aiResult?.content || "Chưa có phân tích.";

  return (
    <aside className="right-col">
      <div className="card dispute">
        <div className="header">
          <p>Kết quả phân tích</p>
        </div>
        <div className="analysis">
          <div className="progress-charts">
            <ProgressCircle percentage={trustScore} size={80} />
          </div>
          <div className="analysis-text">
            <p>Tổng điểm: {trustScore}/100</p>
            <p>{notRecommended}% Không nên mua</p>
          </div>
        </div>
      </div>

      <div className="card suggestion">
        <strong>Đề nghị</strong>
        <p>{trustScore >= 70 ? "Nên mua" : "Cân nhắc trước khi mua"}</p>
        <p><strong>Lý do:</strong> {content}</p>
      </div>
    </aside>
  );
}
