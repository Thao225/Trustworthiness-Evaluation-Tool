import React from "react";
import "../styles/RightColumn.css";
import ProgressCircle from "./ProgressCircle";

export default function RightColumn() {
  const productScore = 75; // ví dụ: 75% nên mua
  const notRecommended = 100 - productScore; // phần % không nên mua

  return (
    <aside className="right-col">
      {/* Đề nghị */}
      <div className="card suggestion">
        <strong>Đề nghị</strong>
        <p>Nên mua .....</p>
      </div>

      {/* Kết quả phân tích */}
      <div className="card dispute">
        <div className="header">
          <p>Kết quả phân tích</p>
        </div>

        <div className="analysis">
          <div className="progress-charts">
            <ProgressCircle percentage={productScore} size={60} />
          </div>

          <div className="analysis-text">
            <p id="should">{productScore}% Nên mua</p>
            <p id="should-not">{notRecommended}% Không nên mua</p>
          </div>
        </div>
      </div>
    </aside>
  );
}
