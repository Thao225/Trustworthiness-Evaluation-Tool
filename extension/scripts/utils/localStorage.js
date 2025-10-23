// Lưu lịch sử
export function saveHistory(data) {
    chrome.storage.local.get(["history"], (result) => {
        const history = result.history || [];
        const currentdate = new Date();
        const newItem = {
            platform: data.platform,
            name: data.name,
            price: data.priceCurrent,
            url: data.url,
            shopName: data.tenShop,
            createdAt: new Date().toISOString(),
            trust_score: data.trust_score,
            content: data.content
        };
        history.push(newItem);
        chrome.storage.local.set({ history });
    });
}

// Lấy theo URL (Promise)
export function getHistoryByUrl(url) {
    return new Promise((resolve) => {
        chrome.storage.local.get(["history"], (result) => {
            const history = result.history || [];
            const item = history.find(h => h.url === url);
            resolve(item || null);
        });
    });
}

