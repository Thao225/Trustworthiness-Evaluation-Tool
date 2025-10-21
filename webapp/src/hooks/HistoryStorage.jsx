// Quản lý lịch sử crawl trong LocalStorage

const STORAGE_KEY = "crawl_history";

export function getHistory() {
  const data = localStorage.getItem(STORAGE_KEY);
  return data ? JSON.parse(data) : [];
}

export function saveToHistory(item) {
  const current = getHistory();
  current.unshift(item);
  localStorage.setItem(STORAGE_KEY, JSON.stringify(current));
}

export function clearHistory() {
  localStorage.removeItem(STORAGE_KEY);
}
