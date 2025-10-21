export function saveHistory(data) {
    chrome.storage.local.get(["history"], (result) => {
        const history = result.history || [];
        var currentdate = new Date();
        var datetime = "Last Sync: " + currentdate.getDay() + "/" + currentdate.getMonth()
        + "/" + currentdate.getFullYear() + " @ "
        + currentdate.getHours() + ":" + currentdate.getMinutes() + ":" + currentdate.getSeconds();
        const newItem = {
            platform : data.platform,
            name: data.name,
            price: data.priceCurrent,
            url: data.url,
            shopName: data.tenShop,
            createdAt: datetime
        };
        history.push(newItem);
        chrome.storage.local.set({ history });
    });
}




