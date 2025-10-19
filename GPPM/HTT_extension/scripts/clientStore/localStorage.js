export function saveHistory(data) {
  // Lấy dữ liệu cũ trong storage
  chrome.storage.local.get(["history"], (result) => {
    const history = result.history || []; // Nếu chưa có thì mảng rỗng

    // Tạo mục mới
    const newItem = {
      name: data.name,
      price: data.price,
      shopName: data.tenShop,
      createdAt: new Date().toISOString()
    };

    // Thêm mục mới vào danh sách
    history.push(newItem);

    // Lưu lại toàn bộ danh sách
    chrome.storage.local.set({ history }, () => {
      console.log("Đã lưu vào lịch sử:", newItem);
    });
  });
}
