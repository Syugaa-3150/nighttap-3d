# 引き継ぎメモ（新しいチャット用）

最終更新：2026-12-08（VS Code 用の説明を追加）。ルール・手順は `CLAUDE.md` を見る。このファイルは「今どこまで進んでいて、次に何をするか」だけを書く。

## 新しいチャットで最初にやること
1. このリポジトリ（Syugaa-3150/nighttap-3d）を作業環境に置き、`CLAUDE.md` とこのファイルを読む。
2. `python3 dev/make_dev.py` で開発版 `/home/claude/v2/index.html` を作る。
3. `cd /home/claude/v2 && npm i three@0.160.0`、`cp dev/tests/*.py /home/claude/`（テストに必要なら `pip install playwright --break-system-packages && playwright install chromium`）。
4. GitHub Issues の新着を確認（`CLAUDE.md` の手順）。

## VS Code（自分のパソコン）で続けるとき
- 開発用スクリプトは場所を自動で切り替える：クラウドなら `/home/claude`、自分のPCならリポジトリ内の `.work/`（Git には入らない）。環境変数 `IKOI_WORK` で指定もできる。
  - 開発版を作る：`python dev/make_dev.py` → `.work/v2/index.html`
  - 公開版に戻す：`python dev/build.py`
  - テスト：`dev/tests/*.py` を `.work/` にコピーしてそこで実行。three は `.work/v2` で `npm i three@0.160.0`。
- **ユーザーのPCに何かを入れる（Python・Playwright・Node など）前に必ず聞く**（「ウイルスが入らないように」の約束）。公式の配布元からだけ入れる。
- Blender の作業（`dev/blender/`）はクラウド専用。PCには入れない。
- VS Code からは **Claude アーティファクトは更新できない**。GitHub Pages だけ更新される。アーティファクトはあとで Claude アプリ側で同じビルドを出して揃える（片方だけ古いままにしない、と報告で伝える）。
- ChatGPT・Gemini（内蔵ブラウザ）、Theysaid、Canva・Adobe・Figma はアプリ側のつながり。VS Code では使えないことがある。使えない時はユーザーに伝えて、アプリ側で頼んでもらう。

## 見つかっているバグ（未修正・優先）
- **白ワインがつかめないことがある**：スパークリングワインのレシピを解放すると、左の棚で手前にあるスパークリングワイン（とグレナデン）が、奥の白ワインへのクリックを奪う。`pour_real.py` で whitewine が `held:false` になる（2026-12-08確認）。棚の並び、または当たり判定（`pickRay`/`pickAnchor`）を直す。直したら `pour_real.py` で全部 `held:true` を確認。

## 最近やったこと（新しい順）
- トマトジュース等が注げない不具合を修正（`ING.rate` に度数を入れていたミス。13材料）。見えない・ロック中のボトルがクリックを奪う不具合も修正。実際に注ぐテスト `dev/tests/pour_real.py` を追加。
- 案内の色（矢印・目印の輪・見回しの合図・手順バナー）を黄色 → 青緑 `#5ee6dd` に変更。
- チュートリアル左パネルを、作業中は「今の目標＋✅できた数」だけの小さい表示に。パネルはクリックを通す（▲小さく／▼くわしく で切替）。
- チュートリアル開始を分かりやすく（手順バナー、番号付き説明、上を向く・下を向くの目標）。
- 連携：ChatGPT・Gemini（内蔵ブラウザ）、Theysaid（AIテストプレイ）、GitHub Issues（報告テンプレート）、Blender（`dev/blender/`）、Adobe・Canva・Figma。

## Theysaid テスト結果（2回目）
- 「はじめる」「見回す」で止まる問題は解消。
- まだ残る問題：**注ぐところで止まる**。右ボタンでグラスを傾けることに気づかない／進み具合が分かりにくい／「スロット」という言葉が分かりにくい。
- グラス操作の分かりやすさは 2/10 のまま。
- 「お試し・料金」への不満はこのゲームには当てはまらない（無視）。
- 再実行（relaunch）は有料枠を使うので、必ずユーザーの了承を取る。

## ユーザーの返事待ち（勝手に始めない）
- **案A**：チュートリアル中はグラスを自動で傾ける（かんたんモードの autoTilt を流用）。
- 小さな修正案：今の目標をもっと目立たせる／「スロット」→「セーブデータ」に言い換え。
- スキル案（bar-ikoi-patch / -test / -release / -ai-collab）はカードで提示済み。保存するかはユーザー次第。

## 公開状態
- GitHub Pages とアーティファクト（slug `3a998a6f-b8d2-43f2-b9eb-e2c821344a9c`）は同じビルド（コミット 8f468dc の index.html）。
