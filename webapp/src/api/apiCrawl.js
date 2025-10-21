
export async function crawlProduct(url, platform = "") {
  const res = await fetch("http://localhost:5000/api/crawl/crawl", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url, platform }),
  });
  return res.json();
}
