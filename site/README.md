# 專案介紹網站（site/）

本資料夾是「金手培訓 Gold Hand Programming」的介紹網站，主體為單一檔案的靜態頁面
（[`index.html`](index.html)），不需任何建置工具或相依套件。

另含 [`decks/`](decks/) 互動教學投影片（在瀏覽器直接開啟）：

- [`decks/dynamic-programming/`](decks/dynamic-programming/) — 動態規劃七大題型（34 頁簡報）
- [`decks/recursion-paths/`](decks/recursion-paths/) — 遞迴數路徑視覺化圖解（單頁）

> 投影片為 SecTools.tw 匯出檔，會透過 CDN（unpkg）載入 React，開啟時需連網。

## 本地預覽

直接以瀏覽器開啟 `index.html` 即可，或啟動簡易伺服器：

```bash
python3 -m http.server 8000 --directory site
```

接著開啟 <http://localhost:8000>。

## 自動部署（GitHub Pages）

專案已設定 GitHub Actions 工作流程
[`.github/workflows/deploy-pages.yml`](../.github/workflows/deploy-pages.yml)：
每次推送到 `main` 分支且 `site/` 內容有異動時，會自動將本資料夾部署到 GitHub Pages。

### 首次啟用步驟

1. 前往 GitHub 專案的 **Settings → Pages**。
2. 在 **Build and deployment → Source** 選擇 **GitHub Actions**。
3. 推送到 `main` 後，Actions 會自動建置並部署；完成後即可由 Pages 網址瀏覽。

> 頁面內容為手動維護，若教材（如 README 的筆記本清單）有大幅更新，記得同步調整
> `index.html`。
