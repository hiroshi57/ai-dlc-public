# User Story: 短縮リンクを解決する

- **ID**: US-002
- **対応 Unit**: リンク管理（link-management）

## ストーリー
- **As a** リンクを受け取った人
- **I want** 短縮コードから元の URL に解決したい
- **So that** 目的のページに到達できる

## 受入基準
- [x] Given 存在する短縮コード / When 解決 / Then 元 URL が返り、クリック数が +1
- [x] Given 存在しないコード / When 解決 / Then NotFound エラー

## 備考 / 未確定（人間確認）
- 期限切れリンクの扱い（本デモでは無期限）。
