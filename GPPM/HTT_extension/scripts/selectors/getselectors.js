import { selectorsShopee } from "./selectorsShopee.js";
import { selectorsLazada } from "./selectorsLazada.js";
import { selectorsTiki } from "./selectorsTiki.js";

export function getSelectors(url) {
      if (url.includes("shopee.vn")) return selectorsShopee;
      if (url.includes("lazada.vn")) return selectorsLazada;
      if (url.includes("tiki.vn")) return selectorsTiki;
      return null;
}