// Lưu lịch sử
export function saveHistory(data) {
    console.log(data)
    chrome.storage.local.get(["history"], (result) => {
        const history = result.history || [];
        const currentdate = new Date();
        const newItem = {
            platform: data.platform,
            name: data.name,
            priceCurrent: data.priceCurrent,
            url: data.url,
            tenShop: data.tenShop,
            createdAt: new Date().toISOString(),
            trust_score: data.trust_score,
            content: data.content
        };
        history.push(newItem);
        chrome.storage.local.set({ history });
    });
}

// Lấy theo URL
export function getHistoryByUrl(url) {
    return new Promise((resolve) => {
        chrome.storage.local.get(["history"], (result) => {
            const history = result.history || [];
            const item = history.find(h => h.url === url);
            resolve(item || null);
        });
    });
}

//Xoá tất cả
export async function clearHistory(){
    chrome.storage.local.clear();
}

//Xoá 1 item
export function deleteItem(index) {
    chrome.storage.local.get("history", function(result) {
        var history = result.history || [];

        var newHistory = [];
        for (var i = 0; i < history.length; i++) {
            if (i !== index) {
                newHistory.push(history[i]);
            }
        }
        chrome.storage.local.set({ "history": newHistory })
    });
}