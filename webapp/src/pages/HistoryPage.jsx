import React from "react";
import Header from "../components/Header.jsx";
import History from "../components/History.jsx";
import "../styles/index.css";

export default function HistoryPage() {
  return (
    <div className="app-container">
      <Header />
      <main className="history-container">
        <History />
      </main>
    </div>
  );
}
