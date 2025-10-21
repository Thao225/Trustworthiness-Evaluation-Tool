import { getSelectors } from '../scripts/selectors/getterSelectors.js';
import { extractData } from '../scripts/utils/extractData.js';
import { saveHistory } from '../scripts/utils/localStorage.js';

// lấy tab hiện tại
async function getCurrentTab() {
    const [tab] = await chrome.tabs.query({ active: true, lastFocusedWindow: true });
    return tab;
}
// lấy dữ liệu
document.addEventListener("DOMContentLoaded", () => {
    const btn = document.getElementById("analyzeBtn");
    if (!btn) return;
    btn.addEventListener("click", async () => {
        const tab = await getCurrentTab();
        const url = tab.url;
        let selectors = getSelectors(url);
        if(!selectors) return;

    const [{result : raw_data}] = await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        func: extractData,
        args: [selectors],
        world: "MAIN"
    });
    const data = { ...raw_data, url: tab.url };
//fetch server
    fetch("http://127.0.0.1:5000/api/save_data", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(msg => alert(msg.message || "Đã gửi dữ liệu thành công"))
    .catch(err => alert("Lỗi gửi dữ liệu: " + err));

    saveHistory(data);
    });
});

    const historyBtn = document.getElementById("historyBtn");
    if (historyBtn) {
          historyBtn.addEventListener("click", () => {
            window.location.href = "history.html";
          });
    }


