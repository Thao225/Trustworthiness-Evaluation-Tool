import React, { useState } from "react";
import { useProductsContext } from "../hooks/ProductsContext";
import { useNavigate } from "react-router-dom";
import "../styles/Header.css";
import { FaHome, FaHistory } from "react-icons/fa";
import { crawlProduct } from "../api/apiCrawl";

export default function Header() {
  const [inputValue, setInputValue] = useState("");
  const [loading, setLoading] = useState(false);
  const { addToHistory } = useProductsContext();
  const navigate = useNavigate();

  const handleClick = async () => {
    if (!inputValue) {
      alert("Vui lòng nhập URL sản phẩm!");
      return;
    }
    setLoading(true);
    try {
      const res = await crawlProduct(inputValue, "tiktok");
      if (res) {
        if (res.data) {
          const product = res.data;
          // Lấy dữ liệu cũ từ localStorage
          let oldData = [];
          const stored = localStorage.getItem("crawl_history");
          if (stored) {
            try {
              oldData = JSON.parse(stored);
            } catch (e) {
              oldData = [];
            }
          }
          // Thêm sản phẩm mới
          const newData = [product, ...oldData];
          localStorage.setItem("crawl_history", JSON.stringify(newData));
          addToHistory(product);
          alert("Phân tích thành công và đã lưu vào lịch sử!");
        } else {
          console.error("Phân tích thất bại:", res.error);
          if (res.error) {
            alert("Phân tích thất bại: " + res.error);
          } else {
            alert("Phân tích thất bại: Không lấy được dữ liệu");
          }
        }
      } else {
        alert("Phân tích thất bại: Không nhận được phản hồi từ server");
      }
    } catch (err) {
      console.error("Lỗi khi phân tích:", err);
      alert("Có lỗi xảy ra khi phân tích!");
    }
    setInputValue("");
    setLoading(false);
  };

  return (
    <header className="header" id="header">
      <div className="header-left" id="header-left">
        <div className="back-btn" id="back-btn" onClick={() => navigate(-1)}>
          <FaHome size={20} />
        </div>
        <div className="url-info card" id="url-info">
          <div className="header-center" id="header-center">
            <input
              type="text"
              id="input-url"
              placeholder="Nhập URL hoặc tên sản phẩm..."
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
            />
            <button
              id="analyze-btn"
              onClick={handleClick}
              disabled={loading}
              className={loading ? "loading" : ""}
            >
              {loading ? "Đang phân tích" : "Phân tích"}
            </button>
          </div>
        </div>
      </div>

      <div className="header-right" id="header-right">
        <div className="nav card" id="nav">
          <button id="home-btn" onClick={() => navigate("/")}>
            <FaHome /> Trang chủ
          </button>
          <button id="history-btn" onClick={() => navigate("/history")}>
            <FaHistory /> Lịch sử
          </button>
        </div>
      </div>
    </header>
  );
}
