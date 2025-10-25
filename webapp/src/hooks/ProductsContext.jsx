import React, { createContext, useContext, useState, useEffect } from "react";
import { getHistory, saveToHistory, clearHistory } from "./LocalStorage.jsx";

const STORAGE_KEY = "crawl_history";
const ProductsContext = createContext();

export function ProductsProvider({ children }) {
  const [history, setHistory] = useState([]);
  const [currentProduct, setCurrentProduct] = useState(null);
  const [statusMessage, setStatusMessage] = useState("");
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    setHistory(getHistory());
  }, []);

  const addToHistory = (product, aiResult) => {
    if (!product) return;
    const newItem = { ...product, aiResult };
    saveToHistory(newItem);
    setHistory(getHistory());
    setCurrentProduct(newItem);
  };

  const clearAll = () => {
    clearHistory();
    setHistory([]);
    setCurrentProduct(null);
    setStatusMessage("");
    setLoading(false);
  };

  const removeItem = (index) => {
    const newHistory = history.filter((_, i) => i !== index);
    localStorage.setItem(STORAGE_KEY, JSON.stringify(newHistory)); // dùng đúng key
    setHistory(newHistory);
  };

  return (
    <ProductsContext.Provider
      value={{
        history,
        addToHistory,
        clearAll,
        removeItem,
        currentProduct,
        setCurrentProduct,
        loading,
        setLoading,
        statusMessage,
        setStatusMessage,
      }}
    >
      {children}
    </ProductsContext.Provider>
  );
}

export const useProductsContext = () => useContext(ProductsContext);
