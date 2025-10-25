import React from "react";
import "../styles/LeftColumn.css";

export default function LeftColumn() {
  return (
    <aside className="left-col">
      {/* Phần chào mừng */}
      <div className="card intro">
        <p>
          <strong>SensePro</strong> là trang web hỗ trợ người dùng xác định độ
          tin cậy của các sản phẩm trên sàn thương mại điện tử một cách dễ dàng
          và trực quan.
        </p>
        <p>
          <strong>SensePro cung cấp cho bạn:</strong>
        </p>
        <ul>
          <li>
            <b>Điểm tin cậy tổng quan:</b> Đánh giá sản phẩm dựa trên nhiều yếu
            tố như giá cả, đánh giá người mua, hành vi người bán và các yếu tố
            liên quan khác.
          </li>
          <li>
            <b>Khuyến nghị thông minh:</b> Gợi ý có nên mua sản phẩm hay không.
          </li>
          <li>
            <b>Chức năng bổ trợ:</b> Xem lại các sản phẩm đã được đánh giá trước
            đó.
          </li>
        </ul>
      </div>

    </aside>
  );
}
