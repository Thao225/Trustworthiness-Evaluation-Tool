import React from "react";
import "../styles/LeftColumn.css";

export default function LeftColumn() {
  return (
    <aside className="left-col">
      <div className="card welcome">
          <img src="./img/logo_Not.png" alt="Logo"/>
        <div>
          <p>Chào mừng đến với</p>
          <h3>Reliability-Assessment-Tool</h3>
          <p>Copyright {'\u00A9'} 2025 HTT</p>
        </div>
      </div>

    </aside>
  );
}
