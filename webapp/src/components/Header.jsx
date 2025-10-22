import React, { useState } from "react";
import { useProductsContext } from "../hooks/ProductsContext";
import { useNavigate } from "react-router-dom";
import { FaHome, FaHistory } from "react-icons/fa";
import "../styles/Header.css";
import { crawlAndAnalyze } from "../api/apiCrawl";

export default function Header() {
  const [inputValue, setInputValue] = useState("");
  const [loading, setLoading] = useState(false);
  const { addToHistory, currentProduct } = useProductsContext();
  const navigate = useNavigate();

  const handleClick = async () => {
    if (!inputValue) return alert("Vui lòng nhập URL!");

    setLoading(true);

    const stored = JSON.parse(localStorage.getItem("crawl_history")) || [];
    const existing = stored.find(item => item.url === inputValue);

    if (existing) {
      // URL đã có trong lịch sử, chỉ set currentProduct
      addToHistory(existing, existing.aiResult);
    } else {
      try {
        const res = await crawlAndAnalyze(inputValue, "tiktok");
        if (res) {
          addToHistory(res.data, res.ai_result);
          alert("Phân tích thành công!");
        } else {
          alert("Phân tích thất bại!");
        }
      } catch (err) {
        console.error(err);
        alert("Có lỗi xảy ra khi phân tích!");
      }
    }

    setInputValue("");
    setLoading(false);
  };

  return (
    <header className="header">
      <div className="header-left">
        <div className="back-btn" onClick={() => navigate(-1)}>
          <FaHome size={20} />
        </div>
        <div className="url-info card">
          <div className="header-center">
            <input
              type="text"
              placeholder="Nhập URL hoặc tên sản phẩm..."
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
            />
            <button onClick={handleClick} disabled={loading}>
              {loading ? "Đang phân tích" : "Phân tích"}
            </button>
          </div>
        </div>
      </div>
      <div className="header-right">
        <div className="nav card">
          <button onClick={() => navigate("/")}>
            <FaHome /> Trang chủ
          </button>
          <button onClick={() => navigate("/history")}>
            <FaHistory /> Lịch sử
          </button>
        </div>
      </div>
    </header>
  );
}
