import React from "react";
import { useProductsContext } from "../hooks/ProductsContext";
import Header from "../components/Header";
import LeftColumn from "../components/LeftColumn";
import MiddleColumn from "../components/MiddleColumn";
import RightColumn from "../components/RightColumn";
import "../styles/index.css";

const Home = () => {
  const { history } = useProductsContext();

  return (
    <div className="app-container">
      <Header />
      <div className="grid">
        <LeftColumn />
        <MiddleColumn />
        <RightColumn /> {/* Hiển thị tiến độ AI */}
      </div>
    </div>
  );
};

export default Home;
