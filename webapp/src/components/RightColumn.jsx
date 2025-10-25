import React from "react";
import { useProductsContext } from "../hooks/ProductsContext";
import ProgressCircle from "./ProgressCircle";
import "../styles/RightColumn.css";

export default function RightColumn() {
  const { currentProduct } = useProductsContext();

  if (!currentProduct) {
    return (
      <aside className="right-col">
        <div className="card dispute">
          <div className="header">
            <p>Kết quả phân tích</p>
          </div>
          <div className="analysis">
            <p>Chưa có sản phẩm nào để phân tích.</p>
          </div>
        </div>
      </aside>
    );
  }

  const aiResult = currentProduct.aiResult;
  const trustScore = aiResult?.trust_score || 0;
  const content = aiResult?.content || "Chưa có phân tích từ AI.";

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
          </div>
        </div>
      </div>
      <div className="card suggestion">
        <strong>Đề nghị</strong>
        <p>{content}</p>
      </div>
    </aside>
  );
}
