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
        historyList.innerHTML = history.map(data => `
            <div class="history-item">
                <b>${data.name}</b><br>
                🏪 ${data.shopName}<br>
                💰 ${Number(data.price).toLocaleString()} đ<br>
                🌐 ${data.platform}<br>
                <small>${new Date(data.createdAt).toLocaleString()}</small><br>
                <button class="open-link" data-url=${data.url}>🔗 Xem sản phẩm</button>
            </div>
        `).join("");

        // ⚡ Gán sự kiện sau khi render xong
        document.querySelectorAll(".open-link").forEach(btn => {
            btn.addEventListener("click", () => {
                const url = decodeURIComponent(btn.dataset.url);
                chrome.tabs.create({ url });
            });
        });
    });

    // 🔙 Nút quay lại popup
    backBtn.addEventListener("click", () => {
        window.location.href = "./popup/popup.html";
    });
});
