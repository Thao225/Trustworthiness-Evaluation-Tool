// ProductsContext.jsx
import React, { createContext, useContext, useState, useEffect } from "react";

// Khóa lưu trữ lịch sử crawl
const STORAGE_KEY = "crawl_history";

// ===================== Quản lý LocalStorage =====================
export function getHistory() {
  const data = localStorage.getItem(STORAGE_KEY);
  return data ? JSON.parse(data) : [];
}

export function saveToHistory(item) {
  const current = getHistory();
  current.unshift(item); // Thêm lên đầu
  localStorage.setItem(STORAGE_KEY, JSON.stringify(current));
}

export function clearHistory() {
  localStorage.removeItem(STORAGE_KEY);
}

// ===================== Context sản phẩm =====================
const ProductsContext = createContext();

export function ProductsProvider({ children }) {
  const [history, setHistory] = useState([]);
  const [currentProduct, setCurrentProduct] = useState(null); // sản phẩm hiện tại

  useEffect(() => {
    setHistory(getHistory());
  }, []);

  // Thêm sản phẩm mới vào lịch sử và cập nhật sản phẩm hiện tại
  const addToHistory = (product) => {
    if (!product) return;
    saveToHistory(product);
    setHistory(getHistory());
    setCurrentProduct(product);
  };

  // Xóa toàn bộ lịch sử
  const clearAll = () => {
    clearHistory();
    setHistory([]);
    setCurrentProduct(null);
  };

  return (
    <ProductsContext.Provider
      value={{
        history,
        addToHistory,
        clearAll,
        currentProduct,
      }}
    >
      {children}
    </ProductsContext.Provider>
  );
}

export const useProductsContext = () => useContext(ProductsContext);
