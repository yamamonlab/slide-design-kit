# 手書きの書体（同梱）

らくがき図解スライドの文字は、欧文と数字を Excalifont、和文を Kosefont JP で組む。どちらも SIL Open Font License 1.1 で、再配布と改変が認められている。Google Fonts では配られていないので、ファイルをこのフォルダに置く。

| ファイル | 書体 | 出どころ | 手を加えたか | sha256 |
|---|---|---|---|---|
| `Excalifont-Regular.woff2` | Excalifont（Excalidraw の手書きの書体）。著作権は Excalidraw | npm の `excalifont` 1.0.0 に入っている woff2（公式の配布元は https://plus.excalidraw.com/excalifont ） | 加えていない | `ee41ec4c06bfa0728665499de6f4b4019e7953119ab20b5aeb5917f1609c3b2a` |
| `KosefontJP-jis.woff2` | Kosefont JP（小賴字體の日本の字形の版）。瀬戸フォント（瀬戸のぞみ）・内海フォント（Max）・cjkFonts 全瀬体をもとに lxgw が作ったもの | npm の `kose-font` 1.0.0（ https://github.com/lxgw/kose-font ）の `fonts/Kosefont-JP.ttf`（sha256 `4a115d6a55a7c330a04239de57f703a65fe630c4edc559deb62111ef85be72af`） | 加えた。字の形は変えず、入れる字を `chars.txt` の 7,053 字（JIS X 0208 の字、ASCII、全角の英数字と記号）に絞り、woff2 にした（fontTools の `pyftsubset`）。元の ttf は約 20MB ある | `c3d2f378b9c7d782c6052a38190bfd0a876794cb5eb1beadeb8ece5092da2bad` |

- ライセンスの全文：`Excalifont-OFL.txt`、`Kosefont-OFL.txt`（どちらも元の配布物に入っていたもの）。
- どちらのライセンスにも Reserved Font Name の指定は見当たらなかった（当資料の確認）。絞った版も元の名前のまま「Kosefont JP」として使っている。
- 書体のファイルだけを売ってはいけない（OFL の決まり）。デッキに入れて配るのは構わない。
- 絞った版にない字（JIS X 0208 の外の字）は、次の候補の書体（Yomogi など）で出る。足したいときは `chars.txt` に字を足して絞り直す。
- このキットは Excalidraw、lxgw、瀬戸フォントの作者とは関係がなく、公認も受けていない。
