import React, { useState, useEffect } from "react";
import { useProductsContext } from "../hooks/ProductsContext";
import { useNavigate } from "react-router-dom";
import { FaHome, FaHistory, FaTimesCircle } from "react-icons/fa";
import "../styles/Header.css";
import { crawlAndAnalyze, cancelCrawl } from "../api/apiCrawl";

export default function Header() {
  const [inputValue, setInputValue] = useState("");
  const [loading, setLoading] = useState(false);
  const [statusMessage, setStatusMessage] = useState("");
  const { addToHistory } = useProductsContext();
  const navigate = useNavigate();

  // Giữ URL khi reload
  useEffect(() => {
    const savedUrl = localStorage.getItem("last_input_url");
    if (savedUrl) setInputValue(savedUrl);
  }, []);

  useEffect(() => {
    localStorage.setItem("last_input_url", inputValue);
  }, [inputValue]);

  // Chặn reload khi đang phân tích
  useEffect(() => {
    const handleBeforeUnload = (e) => {
      if (loading) {
        e.preventDefault();
        e.returnValue = "";
      }
    };
    window.addEventListener("beforeunload", handleBeforeUnload);
    return () => window.removeEventListener("beforeunload", handleBeforeUnload);
  }, [loading]);

  const handleNavigate = (path) => {
    if (loading) {
      setStatusMessage("Đang phân tích. Bấm 'Hủy' trước khi rời trang.");
      return;
    }
    navigate(path);
  };

  //Gửi yêu cầu phân tích
  const handleClick = async () => {
    if (!inputValue.trim()) {
      setStatusMessage("Vui lòng nhập URL!");
      return;
    }

    setLoading(true);
    setStatusMessage("Đang phân tích dữ liệu...");
    try {
      const stored = JSON.parse(localStorage.getItem("crawl_history")) || [];
      const existing = stored.find((item) => item.url === inputValue);

      if (existing) {
        addToHistory(existing, existing.aiResult);
        setStatusMessage("Sản phẩm này đã được phân tích trước đó!");
      } else {
        const res = await crawlAndAnalyze(inputValue, "tiktok");

        if (res?.canceled) {
          setStatusMessage("Quá trình phân tích đã bị hủy.");
          return;
        }

        if (res && res.data) {
          addToHistory(res.data, res.ai_result);
          setStatusMessage("Phân tích thành công!");
        } else {
          setStatusMessage(" Phân tích thất bại!");
        }
      }
    } catch (error) {
      console.error("Lỗi khi phân tích:", error);
      setStatusMessage("Có lỗi xảy ra khi phân tích!");
    } finally {
      setLoading(false);
    }
  };

  // Hủy request
  const handleCancel = () => {
    if (loading) {
      cancelCrawl();
      setLoading(false);
      setStatusMessage("Quá trình phân tích đã bị hủy.");
    }
  };

  return (
    <header className="header">
      <div className="header-left">
        <div className="back-btn" onClick={() => handleNavigate("/")}>
          <FaHome size={20} />
        </div>
      </div>
      <div className="header-center">
        <input
          type="text"
          placeholder="Nhập URL..."
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          disabled={loading}
        />
        <div className="button-group">
          <button
            onClick={handleClick}
            className="analyze-btn"
            disabled={loading}
          >
            {loading ? "Đang phân tích..." : "Phân tích"}
          </button>
          <button
            onClick={handleCancel}
            className="cancel-btn"
            disabled={!loading}
          >
            <FaTimesCircle /> Hủy
          </button>
        </div>
        {statusMessage && (
          <div className="status-message">
            {statusMessage}
          </div>
        )}
      </div>
      <div className="header-right">
        <div className="nav card">
          <button onClick={() => handleNavigate("/")}>
            <FaHome /> Trang chủ
          </button>
          <button onClick={() => handleNavigate("/history")}>
            <FaHistory /> Lịch sử
          </button>
        </div>
      </div>
    </header>
  );
}
