import React, { createContext, useContext, useState, useEffect } from "react";

const ProductsContext = createContext();

export function ProductsProvider({ children }) {
  const [history, setHistory] = useState([]);
  const [currentProduct, setCurrentProduct] = useState(null);

  // Load từ localStorage khi load trang
  useEffect(() => {
    const stored = JSON.parse(localStorage.getItem("crawl_history")) || [];
    setHistory(stored);
    // Không set currentProduct từ lịch sử khi load trang
    // currentProduct sẽ chỉ được set khi người dùng nhập URL
  }, []);

  const addToHistory = (product, aiResult) => {
    if (!product) return;

    const exists = history.find(item => item.url === product.url);
    if (exists) {
      // URL đã có, chỉ update currentProduct
      setCurrentProduct(exists);
      return;
    }

    const newItem = { ...product, aiResult };
    const newHistory = [newItem, ...history];
    setHistory(newHistory);
    setCurrentProduct(newItem);
    localStorage.setItem("crawl_history", JSON.stringify(newHistory));
  };

  const clearAll = () => {
    localStorage.removeItem("crawl_history");
    setHistory([]);
    setCurrentProduct(null);
  };

  return (
    <ProductsContext.Provider
      value={{
        history,
        currentProduct,
        addToHistory,
        clearAll,
      }}
    >
      {children}
    </ProductsContext.Provider>
  );
}

export const useProductsContext = () => useContext(ProductsContext);
