import {clearHistory, deleteItem} from '../scripts/utils/localStorage.js'

document.addEventListener("DOMContentLoaded", () => {
    const historyList = document.getElementById("historyList");
    const backBtn = document.getElementById("backBtn");

    // Lấy dữ liệu từ storage
    chrome.storage.local.get(["history"], (result) => {
        const history = result.history || [];

        if (history.length === 0) {
            historyList.innerHTML = "<p>Chưa có lịch sử phân tích</p>";
            return;
        }

        // Render lịch sử
        historyList.innerHTML = history.map((data, index)=> `
            <div class="history-item" data-index="${index}">
                <b>${data.name}</b><br>
                Tên cửa hàng : ${data.tenShop}<br>
                Tên nền tảng : ${data.platform}<br>
                Độ tin cậy : ${data.trust_score}<br>
                <small>${new Date(data.createdAt).toLocaleString()}</small><br>
                <div class="button-row">
                    <button class="open-link" data-url=${data.url}>🔗 Xem sản phẩm</button>
                    <button class= "deletebtn"><i class="fa-solid fa-trash "></i> Xóa sản phẩm</button>
                </div>
            </div>
        `).join("");

        // Gán sự kiện sau khi render xong
        document.querySelectorAll(".open-link").forEach(btn => {
            btn.addEventListener("click", () => {
                const url = decodeURIComponent(btn.dataset.url);
                chrome.tabs.create({ url });
            });
        });
        // xoá 1 lịch sử
        document.querySelectorAll(".deletebtn").forEach((btn) => {
            btn.addEventListener("click", (e) => {
                const item = e.target.closest(".history-item");
                const index = parseInt(item.dataset.index);
                deleteItem(index);
                item.remove();
                if (history.length === 0)
                    historyList.innerHTML = "<p>Chưa có lịch sử phân tích</p>";
            });
        });
    });

    // nút quay lại popup
    backBtn.addEventListener("click", () => {
        window.location.href = "../popup/popup.html";
    });

    // nút xoá tất cả
    const removeAllBtn = document.getElementById("removeAllBtn")
    removeAllBtn.addEventListener("click", () => {
        clearHistory();
        historyList.innerHTML = "<p>Chưa có lịch sử phân tích</p>";
    });

});