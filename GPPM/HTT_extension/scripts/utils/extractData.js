export async function extractData(selectors) {
    function getText(sel) {
        const el = document.querySelector(sel);
        return el ? el.innerText.trim() : "";
    }

    function getAllText(sel) {
        const elements = document.querySelectorAll(sel);
        let texts = [];
        elements.forEach(e=>{
            texts.push(e.innerText.trim());
        });
        return texts;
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
    function parseNumber(str) {
        const match = str.replace(/\./g, "").match(/\d+/);
        return match ? parseInt(match[0], 10) : 0;
    }

    function parsePrice(str) {
        return parseInt(str.replace(/[^\d]/g, ""), 10) || 0;
    }

    function parseRating(str) {
        const match = str.match(/[\d.,]+/);
        return match ? parseFloat(match[0].replace(",", ".")) : 0;
    }

    function getReviews(selReviewItem, selStar, selComment, selImage) {
        const reviewEls = document.querySelectorAll(selReviewItem);
        return Array.from(reviewEls).map(item => {
            const stars = item.querySelectorAll(selStar).length;

            //xử lý comment
            const commentEls = item.querySelectorAll(selComment);
            const comment = Array.from(commentEls)
                .map(el => el.innerText.trim())
                .filter(Boolean);


            //xử lý ảnh
            const imageEls = item.querySelectorAll(selImage);
            //background-image
            let img;
            imageEls.forEach(e => {
                const style = e.style.backgroundImage;
                if (style?.startsWith('url("'))
                    img = style.slice(5, -2);
                else if (e.getAttribute("src") || e.getAttribute("data-src"))
                    img= e.src.trim();
            });
            return { stars, comment, img };
    });

}
    const raw = {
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
        reviews: getReviews(selectors.reviewItem, selectors.starOfComment,selectors.comment, selectors.srcAnhReview),
        ProductUrl: getAllImage(selectors.ProductUrl),
        year: getText(selectors.year)
  };

    const data = {
        ...raw,
        priceOrigin: parsePrice(raw.priceOrigin),
        priceCurrent: parsePrice(raw.priceCurrent),
        luotBan: parseNumber(raw.luotBan),
        luotDanhGia: parseNumber(raw.luotDanhGia),
        luotDanhGiaShop: parseNumber(raw.luotDanhGiaShop),
        AvgReview: parseRating(raw.AvgReview),
        nguoitheodoi: parseNumber(raw.nguoitheodoi),
    };

    return data
}