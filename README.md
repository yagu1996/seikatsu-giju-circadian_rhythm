# 生活支援技術：サーカディアンリズム ワークアプリ（Streamlit Cloud用）

## ファイル構成
- `app.py` : Streamlit アプリ本体
- `requirements.txt` : 依存パッケージ
- `.streamlit/config.toml` : ライトモード固定設定

## Streamlit Community Cloud 公開手順
1. GitHub に新規リポジトリを作成し、展開したファイルをすべてアップロードします（`.streamlit/config.toml` もフォルダごと配置）。
2. Streamlit Community Cloud (https://share.streamlit.io/) で「Create app」→ 対象リポジトリを選択。
3. Main file path に `app.py` を指定して「Deploy」をクリックします。
