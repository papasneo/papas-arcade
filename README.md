# Papas Arcade

Papas が AI と一緒に作ったゲームを置くホームページ。綴りは **Papas Arcade**。

公開先: https://papasneo.github.io/papas-arcade/ （GitHub Pages / リポジトリ papasneo/papas-arcade）

## 収録ゲーム（2026-12-10）

| 区分 | ゲーム | URL |
| --- | --- | --- |
| イチオシ | ぱたぱたさとこ | https://papasneo.github.io/patapata-satoko/ |
| 開発中（画像のみ紹介） | ときめきさとこメモリアル | https://papasneo.github.io/tokimeki-satoko/ |
| 過去のゲーム達 | ペンペンレース / ぴたっと便 3D（パズル） / ぱぱずぱずるさばいばーず / BREAK SURVIVOR（シューティング） / Adaptive Hunter / BOMB SURVIVOR / 余命100歩 / LAST WARD / 隣、来る？ / electoral-teal（タイトル未確認） | 各ゲームの詳細は games.json |

各ゲームのタイトル・説明は、実際のページから取得したものだけを使う（捏造しない）。
取得できなかったものは games.json にその旨を記録する。

## ファイル

- `index.html` — ポータル本体（静的HTML）
- `games.json` — ゲーム一覧データ（タイトル・説明・画像の出典つき）
- `manifest.json` / `sw.js` / `icon-*.png` — ポータル自体の PWA 対応
- `assets/` — カード画像（実素材が無いゲームは `build_assets.py` で生成したプレースホルダー）
- `build_assets.py` — カード画像の生成スクリプト

## ゲームの追加方法

1. `games.json` に項目を追加（タイトル・説明は実ページから取得）
2. カード画像を `assets/` に用意
3. `index.html` にカードを追加して push
