export async function extractData(selectors) {

    await new Promise(resolve => setTimeout(resolve, 1000));
    try {
        window.scrollTo(0, document.body.scrollHeight);
        await new Promise(resolve => setTimeout(resolve, 500));

        // Cuộn về lại vị trí đầu trang
        window.scrollTo(0, 0);
        await new Promise(resolve => setTimeout(resolve, 500));
        }
    catch (e) {
        console.warn("Lỗi khi mô phỏng cuộn trang.");
    }

    function getText(sel) {
        const el = document.querySelector(sel);
        return el ? el.innerText.trim() : null;
    }

    function getAllText(sel) {
        const elements = document.querySelectorAll(sel);
        let texts = [];
        elements.forEach(e=>{
            texts.push(e.innerText.trim());
        });
        return texts.length > 0 ? texts : null;
    }

    function getAllImage(sel) {
        const elements = document.querySelectorAll(sel);
        const srcs = [];

        elements.forEach(e => {
            const style = e.style.backgroundImage;
            if (style?.startsWith('url("'))
                srcs.push(style.slice(5, -2));
            else if (e.getAttribute("src"))
                srcs.push(e.getAttribute("src").trim());
            else if (e.getAttribute("data-src"))
                srcs.push(e.getAttribute("data-src").trim());
        });
            return srcs.length > 0 ? srcs : null;
    }

    function getReviews(selReviewItem, selStar, selComment, selImage) {
        if (!selReviewItem) return null;

        const reviewEls = document.querySelectorAll(selReviewItem);
        if (reviewEls.length === 0) return null;

        let arr = Array.from(reviewEls).map(item => {
            const stars = item.querySelectorAll(selStar).length;

            const commentEls = item.querySelectorAll(selComment);
            const comment = Array.from(commentEls)
                .map(el => el.innerText.trim())
                .filter(Boolean);

            const imageEls = item.querySelectorAll(selImage);
            let img = null;

            imageEls.forEach(e => {
                const style = e.style.backgroundImage;
                if (style?.startsWith('url("')) {
                    img = style.slice(5, -2);
                } else {
                    const src = e.getAttribute("src") || e.getAttribute("data-src");
                    if (src) img = src.trim();
                }
            });
            return { stars, comment: comment.length > 0 ? comment : null, img };
        });
        return arr.length > 0 ? arr : null;
    }

    function parseNumber(str) {
        if (!str) return null;
        str = str.toLowerCase().replace(/\./g, "").trim(); //chuan hoa
        const match = str.match(/[\d.,]+/);
        if (!match) return null;
        // Chuyển về số thực (dấu phẩy thành dấu chấm)
        let num = parseFloat(match[0].replace(",", "."));
        if (isNaN(num)) return null;
        if (str.includes("k") ||str.includes("nghìn") || str.includes("nghin") || str.includes("ngan") || str.includes("thousand")){
            num *= 1000;
        }
        else if (str.includes("tr")||str.includes("triệu")||str.includes("trieu")||str.includes("m")||str.includes("million")){
            num *= 1000000;
        }
        else if (str.includes("tỷ")||str.includes("ty")||str.includes("b")||str.includes("billion")) {
            num *= 1000000000;
        }
        return Math.round(num);
    }

    function parsePrice(str) {
        return parseInt(str.replace(/[^\d]/g, ""), 10) || null;
    }

    function parseRating(str) {
        const match = str.match(/[\d.,]+/);
        return match ? parseFloat(match[0].replace(",", ".")) : null;
    }

    function getLable(sel){
        const elements = document.querySelectorAll(sel);
        if(elements.length > 0) return "Mall"
        return null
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
        tilevanchuyen : getText(selectors.tilevanchuyen),
        ProductUrl: getAllImage(selectors.ProductUrl),
        year: getText(selectors.year),
        lable: getLable(selectors.lable)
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