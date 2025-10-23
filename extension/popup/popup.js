import { getSelectors } from '../scripts/selectors/getterSelectors.js';
import { extractData } from '../scripts/utils/extractData.js';
import { saveHistory, getHistoryByUrl } from '../scripts/utils/localStorage.js';

// Lấy tab hiện tại
async function getCurrentTab() {
    const [tab] = await chrome.tabs.query({ active: true, lastFocusedWindow: true });
    return tab;
}

// Hiển thị sản phẩm và thanh trust-bar
function displayProduct(data) {
    const resultBox = document.getElementById("result");
    if (!resultBox) return;
    const trustScore = data.trust_score || 0;
    const content = ai.content || "Chưa có phân tích.";

    resultBox.innerHTML = `
        <div class="item">
            <label>Tên sản phẩm</label>
            <div class="text-box">${data.name}</div>
            <label>Tên cửa hàng</label>
            <div class="text-box">${data.tenShop}</div>
            <label>Giá hiện tại</label>
            <div class="text-box">${data.priceCurrent} đ</div>
        </div>
        <div class="trust-score-container">
            <label>Độ tin cậy:</label>
            <div class="trust-bar-bg">
                <div class="trust-bar" id="trustBar" style="width:0%"></div>
                <span class="trust-value" id="trustValue">0/100</span>
            </div>
            <p id="recommendation"></p>
            <p>Lý do: ${content}</p>
        </div>
    `;

    const trustBar = document.getElementById("trustBar");
    const trustValue = document.getElementById("trustValue");
    const recommendation = document.getElementById("recommendation");

    setTimeout(() => {
        trustBar.style.width = trustScore + "%";
        trustValue.textContent = trustScore + "/100";
        recommendation.textContent = trustScore >= 70 ? "Nên mua" : "Cân nhắc trước khi mua";
    }, 50);
}

// Phân tích sản phẩm
export async function analyzeProduct() {
    const resultBox = document.getElementById("result");
    resultBox.innerHTML = `<div class="placeholder"><p class="decs">Đang phân tích dữ liệu...</p></div>`;

    const tab = await getCurrentTab();
    if (!tab) return alert("Không lấy được tab hiện tại!");

    const url = tab.url;

    // Kiểm tra localStorage trước
    const existing = await getHistoryByUrl(url);
    if (existing) {
        displayProduct(existing);
        alert("Đã lấy dữ liệu từ lịch sử!");
        return existing;
    }

    const selectors = getSelectors(url);
    if (!selectors) return alert("Không hỗ trợ link này!");

    // Lấy dữ liệu từ content script
    const [{ result: raw_data }] = await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        func: extractData,
        args: [selectors],
        world: "MAIN"
    });

    const crawlData = { ...raw_data, url };

    if (!crawlData || !crawlData.name) return alert("Link không phải sản phẩm.");
    console.log("Sending to AI API:", crawlData);

    try {
        // Gửi dữ liệu lên AI
        const aiRes = await fetch("http://127.0.0.1:5000/api/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ data: crawlData })
        });

        if (!aiRes.ok) throw new Error("AI API lỗi: " + aiRes.status);

        const aiResult = await aiRes.json();
        const fullData = { ...crawlData,
                            trust_score: aiResult.trust_score,  // thêm trường tổng quát
                            content: aiResult.content};

        // --- Gửi dữ liệu sang /save_data ---
        try {
            const saveRes = await fetch("http://127.0.0.1:5000/api/extension/save_data", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(fullData)
            });
            const saveJson = await saveRes.json();
            console.log("Kết quả lưu dữ liệu trên server:", saveJson);
        } catch (err) {
            console.error("Lỗi khi gửi dữ liệu sang save_data:", err);
        }

        // Hiển thị sản phẩm + thanh trust-bar
        displayProduct(fullData);

        // Lưu vào lịch sử localStorage
        saveHistory(fullData);

    } catch (err) {
        console.error(err);
        alert("Lỗi khi gửi dữ liệu AI: " + err.message);
    }
}


// DOM events
document.addEventListener("DOMContentLoaded", () => {
    const analyzeBtn = document.getElementById("analyzeBtn");
    const historyBtn = document.getElementById("historyBtn");
    const webBtn = document.getElementById("webBtn");

    if (analyzeBtn) analyzeBtn.addEventListener("click", async () => {
        try { await analyzeProduct(); }
        catch (err) { console.error(err); alert("Lỗi khi phân tích: " + err.message); }
    });

    if (historyBtn) historyBtn.addEventListener("click", () => {
        window.location.href = "../history/history.html";
    });

    if (webBtn) webBtn.addEventListener("click", () => {
        chrome.tabs.create({ url: chrome.runtime.getURL("webapp/index.html") });
    });
});
