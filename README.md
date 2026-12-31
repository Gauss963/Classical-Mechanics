# Classical Mechanics · 第三版

Herbert Goldstein、Charles Poole、John Safko 著。以資料夾中 647 頁的 [Classical Mechanics.pdf](Classical%20Mechanics.pdf) 為底本。A4 雙面重排版共 488 頁，保留原書的公式、圖表、節與習題編號。

- [閱讀全書](main.pdf) · [原稿與新版逐頁對照](compare.html) · [校對紀錄與已知差異](PROOFREADING.md)
- [主檔](main.tex) 以 `\include{cover}` 載入 [TikZ 封面](cover.tex)，第 2 頁全白。書名頁、目錄、序文後接第 1 至 13 章、附錄 A、B、選書及兩份索引。
- 章節檔保留既有命名 `chapter1.tex` 至 `chapter13.tex`。圖檔在 [figures/](figures/)，前六章沿用 `fig3-14.tex` 等檔名，後續採 `fig7.1.tex` 等。用 `\input` 或封裝它的 `\bookfig` 載入。圖解中的色彩用於區分曲線、向量和旋轉方向。
- `\origpage{382}` 標示原書頁首。目錄使用新版印刷頁碼，正文及索引引用的原書頁碼可點擊。對照頁的新版數字從封面開始計算，等於正文印刷頁碼加 10。§ 標示重排校註，原有腳註另用星號、劍號等。
- 原始碼壓縮檔包含編譯所需的 TeX 與繪圖資產、工具及對照清單。兩份原版 PDF、編譯產物和逐頁預覽圖留在工作目錄。

## 編譯

在專案根目錄執行。已用 Tectonic 0.17.0 驗證。第一次執行需要能取得 Tectonic 的套件與字型。單純編書不需 Python、原稿或預先編好的封面。**請連續執行兩次，保留中間檔**。在全新目錄只執行一次時，曾產生 489 頁的暫版，第 12 章末題圖會落到下一頁。第二次執行後確認為 488 頁。

```sh
tectonic --keep-logs --keep-intermediates main.tex
tectonic --keep-logs --keep-intermediates main.tex
```

下列工具使用 Python 3.12、PyMuPDF 和 Pillow，可在 General 環境執行。也可以直接執行 `python tools/book.py` 自動完成兩次編譯、重建對照清單和檢查 PDF。單章預覽依主檔擷取前言區，會保留章號。單獨編譯時，跨章引用只顯示編號。正式目錄及跨章連結以全書為準。

```sh
python tools/chapter.py front 1 2 3 4 5 6 7 8 9 10 11 12 13 A B bibliography authors bookindex
python tools/proofs.py
python tools/check.py
```

## 使用與更新逐頁對照

直接在瀏覽器開啟 [compare.html](compare.html)。左右鍵切換原稿，右側箭頭單獨切換新版。可查「頁 382」「節 7.2」「7.32′」「圖 11.8(c)」「表 B.3」「題 8.19」「題圖 12.5」。同號有多個位置時，點選列出的原頁。每頁顯示原始檔與行號。原書一頁可跨到新版數頁，浮動圖表也可用按鈕直接定位。

工作目錄已備妥圖像。若從壓縮檔重建對照頁，先將 647 頁底本放在根目錄並命名為 `Classical Mechanics.pdf`。執行過上述編譯後再執行以下指令。只改排版時，省去 `old` 那一步即可。最後一項為選用的 Node.js 測試。

```sh
python tools/render.py old
python tools/render.py new
python tools/proofs.py
python tools/check.py --parts --images
node tools/webtest.cjs
```

[原頁](proof/pages.tsv)、[公式](proof/equations.tsv)、[節](proof/sections.tsv)、[圖](proof/figures.tsv)、[表](proof/tables.tsv) 與 [含習題的完整清單](proof/items.tsv) 為 UTF-8 TSV。`scan` 是原 PDF 的實際頁序，`folio` 是原書印刷頁，`pdf` 是新版實際頁序。`pdf_first` 到 `pdf_last` 是包含相關浮動圖表的查閱範圍，頁面交界可能重疊。

## 第 11 章數值圖

[繪圖程式](tools/chaos.py) 與 [積分器](tools/orbits.c) 可重建 [figures/plots/](figures/plots/) 的 10 份 PDF。需要 NumPy、Matplotlib 及支援 C 的 `cc`。圖 11.10 的兩份座標表在 `tools/islands-a.csv` 與 `tools/islands-b.csv`。各圖仍由獨立的 TikZ 檔安排子圖和標記。密集散點在 PDF 中以 480 dpi 輸出，文字及座標軸保持向量。重算後須再編譯並更新對照頁。

```sh
python tools/chaos.py
```
