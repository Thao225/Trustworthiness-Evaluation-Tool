import {getSelectors} from './selectors/getselectors.js'
import {extractData} from './extractData.js'
import {saveHistory} from './clientStore/localStorage.js'

// lấy tab hiện tại
async function getCurrentTab() {
    const [tab] = await chrome.tabs.query({ active: true, lastFocusedWindow: true });
    return tab;
}
// lấy dữ liệu
document.addEventListener("DOMContentLoaded", () => {
    const btn = document.getElementById("crawlBtn");
    if (!btn) return;
    btn.addEventListener("click", async () => {
        const tab = await getCurrentTab();
        const url = tab.url;
        let selectors = getSelectors(url);
        if(!selectors) return;

    const [{result : data}] = await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        func: extractData,
        args: [selectors],
        world: "MAIN"
    });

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
