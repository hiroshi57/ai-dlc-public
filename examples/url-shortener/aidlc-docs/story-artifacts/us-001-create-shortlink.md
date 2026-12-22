# User Story: 短縮リンクを作成する

- **ID**: US-001
- **対応 Unit**: リンク管理（link-management）

## ストーリー
- **As a** 社内メンバー
- **I want** 長い URL を短いリンクにしたい
- **So that** 共有しやすくなる

## 受入基準
- [x] Given 有効な URL / When 作成を要求 / Then 一意な短縮コードが返る
- [x] Given 同じ URL を再度 / When 作成 / Then 新しいコードでも既存コードでも可（本デモは常に新規コード）
- [x] Given 不正な URL（http/https でない）/ When 作成 / Then エラーになる

## 備考 / 未確定（人間確認）
- 既存 URL の重複排除をするか（本デモでは常に新規発行）。
