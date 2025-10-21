import React, { createContext, useContext, useState, useEffect } from "react";
import { saveToHistory, getHistory } from "./HistoryStorage.jsx";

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
    setHistory(getHistory());
    setCurrentProduct(product);
  };

  // Xóa toàn bộ lịch sử
  const clearAll = () => {
    localStorage.removeItem("crawl_history");
    setHistory([]);
    setCurrentProduct(null);
  };

  return (
    <ProductsContext.Provider value={{history,addToHistory,clearAll,currentProduct,}} >
      {children}
    </ProductsContext.Provider>
  );
}


export const useProductsContext = () => useContext(ProductsContext);
