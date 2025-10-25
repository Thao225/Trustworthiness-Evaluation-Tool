const STORAGE_KEY = "crawl_history";

export function getHistory() {
  const data = localStorage.getItem(STORAGE_KEY);
  return data ? JSON.parse(data) : [];
}

export function saveToHistory(item) {
  const current = getHistory();
  const exists = current.find((p) => p.url === item.url);

  if (exists) {
    return;
  } else {
    current.unshift(item);
    localStorage.setItem(STORAGE_KEY, JSON.stringify(current));
  }
}

export function clearHistory() {
  localStorage.removeItem(STORAGE_KEY);
}
