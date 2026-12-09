# Diagram

ノード・接続線・ゾーン・注記をデータで受け取り、4px グリッドの上に組む図の部品で、接続線は直角に曲げて角だけ丸め、SVG に読み上げ用の `title` と `desc` を付ける。

## 渡すもの

- `width`・`height`：図の大きさ（px、4の倍数）。スライドの本文全幅は 1728。
- `id`：図ごとの接頭辞（`support-flow`）。`title`（60字以内）と `desc`（何を示す図かを1文）は必ず書く。
- `nodes`：`{ id, x, y, w, h, name, sub, tag, variant }`。座標・寸法は4の倍数、幅は 200〜400、高さ 96 以上。`variant` は `default`・`focal`・`ai`・`store`・`external`・`optional`（`Node` を参照）。
- `edges`：`{ from, to, fromSide, toSide, fromAt, toAt, via, tone, dashed, label, arrow }`。
  - 辺（`r`・`l`・`t`・`b`）を省くと、位置関係から自動で選ぶ。
  - 同じ辺から複数出すときは `fromAt`・`toAt` に `k ÷ (N＋1)` を渡す。
  - 自動の経路が他のノードを横切るときは `via` に曲がり角の座標を渡す（直角になるように）。
  - `tone`：`ink`（既定）・`shu`（主経路、3px、1本だけ）・`ai`（外部・API）・`usu`（脇役）。
  - `dashed`：任意・戻り・非同期。`label`：10字まで。
- `zones`：`{ x, y, w, h, label }`。`sunk` の地に `kei` の縁、左上に等幅のラベル。4つまで。
- `notes`：`{ x, y, w, text, from, to }`。明朝の注記と、`from` から `to` への破線。2つまで。
- `legend`：`[{ box: 'ai', label }, { tone: 'ai', label }, { dashed: true, label }]`。図の下に横一列。
- `fit`：単体で置くときに親の幅へ縮小する。

## 使い方

- 量の上限（ノード7・線10・焦点2・注記2）を超えたら2枚に分ける（`diagram.md`）。
- 線を交差させない。交差するならノードを動かすか `via` で回す。
- 焦点（`focal` ノードと `shu` の線）は「この図で一番見てほしい所」だけ。
