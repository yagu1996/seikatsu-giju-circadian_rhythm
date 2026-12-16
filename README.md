# 生活支援技術：サーカディアンリズム ワークアプリ（Streamlit Cloud用・自動保存対応版）

## ファイル構成
- `app.py` : Streamlit アプリ本体（全漢字ルビ付き・強制ライトモード・ブラウザ自動保存・貼付けコピー・TXT/CSV保存対応）
- `requirements.txt` : 依存パッケージ（`streamlit`, `streamlit-js-eval`）
- `.streamlit/config.toml` : ライトモード固定設定

## 更新手順（既存リポジトリの上書き）
1. GitHub リポジトリ上の `app.py` と `requirements.txt` の両方を、このパッケージ内のファイルで上書きしてください。
   （※ `requirements.txt` に `streamlit-js-eval>=0.1.7` を追加することが必須です）
2. 上書きすると Streamlit Community Cloud が自動で再ビルド・再デプロイされます。
