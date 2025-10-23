let controller = null;

export async function crawlAndAnalyze(url, platform = "") {
  if (controller) controller.abort();
  controller = new AbortController();

  try {
    const res = await fetch("http://localhost:5000/api/crawl/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url, platform }),
      signal: controller.signal,
    });

    if (!res.ok) {
      console.error(` HTTP ${res.status}: ${res.statusText}`);
      return { error: `Server trả về lỗi ${res.status}` };
    }

    let data;
    try {
      data = await res.json();
    } catch {
      return { error: "Lỗi phân tích JSON phản hồi từ server!" };
    }

    controller = null;
    return data;
  } catch (error) {
    if (error.name === "AbortError") {
      console.warn("Request đã bị hủy.");
      return { canceled: true };
    } else {
      console.error("Lỗi khi gọi API crawl:", error);
      return { error: error.message || "Lỗi không xác định." };
    }
  }
}
export function cancelCrawl() {
  if (controller) {
    controller.abort();
    controller = null;
  }
}
