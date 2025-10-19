export async function extractData(selectors) {
    function getText(sel) {
        const el = document.querySelector(sel);
        return el ? el.innerText.trim() : "";
      }

    function getAllText(sel) {
        return Array.from(document.querySelectorAll(sel)).map(el => el.innerText.trim());
    }

    function getAllImage(sel) {
      const elements = document.querySelectorAll(sel);
      const srcs = [];

      //background-imgage
      elements.forEach(e => {
          const style = e.style.backgroundImage;
          if (style?.startsWith('url("'))
            srcs.push(style.slice(5, -2));
          else if (e.getAttribute("src") || e.getAttribute("data-src"))
            srcs.push(e.src.trim());
      });
      return srcs;
    }

    const data = {
            platform: selectors.platform,
            name: getText(selectors.name),
            priceOrigin: getText(selectors.priceOrigin),
            priceCurrent: getText(selectors.priceCurrent),
            luotBan: getText(selectors.luotBan),
            luotDanhGia: getText(selectors.luotDanhGia),
            AvgReview: getText(selectors.AvgReview),
            tenShop: getText(selectors.tenShop),
            luotDanhGiaShop: getText(selectors.luotDanhGiaShop),
            tilephanhoi: getText(selectors.tilephanhoi),
            nguoitheodoi: getText(selectors.nguoitheodoi),
            comments : getAllText(selectors.comment),
            reviewImages: getAllImage(selectors.srcAnhReview)
    };
    return data
}