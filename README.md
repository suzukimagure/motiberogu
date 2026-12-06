# モチベろぐ（motiberogu）

学習とやる気のデスクトップアシスタント。課題の管理と「やる気ポイント」で、勉強のモチベーションを保つための tkinter アプリです。

## 機能

- **課題管理**：科目名・内容・期限・優先度つきで課題を追加／編集／完了。キーワード検索と完了履歴の表示にも対応
- **やる気ポイント**：課題を完了すると +1 ポイント。ポイント数に応じて応援メッセージが変わります
- **日記**：その日の日記を書いて、あとから読み返せます
- **マインスイーパー**：やる気ポイント25以上で開放される 5×5 のミニゲーム。クリアで +5 ポイント

データはすべてローカルの SQLite（`motivelog.db`）に保存されます。

## 動かし方

必要なもの：Python 3（tkinter は標準ライブラリ）

```bash
python motivelog_main.py
```

初回起動時に `motivelog.db` が自動で作られます。

## ファイル構成

| ファイル | 役割 |
| --- | --- |
| `motivelog_main.py` | 画面（GUI）と全体の流れ |
| `motivelog_tasks.py` | 課題データの操作 |
| `motivelog_journal.py` | 日記データの操作 |
| `motivelog_rewards.py` | やる気ポイントの操作 |
| `motivelog_db.py` | DB 接続の共通処理 |
| `minigame_minesweeper.py` | マインスイーパー |

## ライセンス

MIT License（`LICENSE` を参照）

© openmura_system
