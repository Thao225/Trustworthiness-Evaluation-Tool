export async function crawlAndAnalyze(url, platform="") {
  const res = await fetch("http://localhost:5000/api/crawl/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url, platform }),
  });
  return res.json(); // { data: crawlData, ai_result: aiResult }
}
