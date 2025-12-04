# Niji-Collector (にじさんじ推し情報収集システム)

Niji-Collector は、にじさんじ公式ニュースやその他のソースから「推し」の情報を自動収集し、整理・要約して通知するシステムです。
AIを活用して情報を要約し、Discordへの通知やチャット形式での過去情報の検索（RAG）を可能にします。

## ✨ 主な機能

*   **自動情報収集**:
    *   **公式サイト**: Playwrightを使用して、動的なにじさんじ公式ニュースページから最新記事をスクレイピング。
    *   **Twitter (X)**: 指定したアカウントのポストを収集（拡張可能）。
*   **AIによる処理**:
    *   **要約**: OpenAI (GPT-4) または Google Gemini を使用して、ニュース内容を要約。
    *   **スケジュール抽出**: 記事からイベント日時やタイトルを自動抽出。
*   **通知 & 連携**:
    *   **Discord**: 新着情報をリッチなEmbed形式でWebhook通知。
    *   **Google Calendar**: 抽出したスケジュールをカレンダーに自動登録（スタブ実装）。
*   **チャット検索 (RAG)**:
    *   収集したデータをベクトルデータベース (ChromaDB) に保存。
    *   CLIチャットインターフェースを通じて、「最近のイベントは？」のように自然言語で過去の情報を検索可能。

## 📦 インストール

### 前提条件
*   Python 3.10 以上
*   Chrome ブラウザ (Playwright用)

### セットアップ手順

1.  **リポジトリのクローン**
    ```bash
    git clone https://github.com/your-username/Niji-Collector.git
    cd Niji-Collector
    ```

2.  **依存ライブラリのインストール**
    ```bash
    pip install -r requirements.txt
    python -m playwright install chromium
    ```

3.  **設定ファイルの準備**
    `config/secrets.env.example` をコピーして `config/secrets.env` を作成し、APIキーを設定します。

    ```bash
    cp config/secrets.env.example config/secrets.env
    ```

    **`config/secrets.env` の内容:**
    ```env
    # AI API (どちらか必須)
    OPENAI_API_KEY=sk-...
    GEMINI_API_KEY=...

    # 通知 (必須)
    DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/...

    # その他 (任意)
    TWITTER_API_KEY=...
    GOOGLE_CREDENTIALS_PATH=config/google_credentials.json
    ```

4.  **収集設定**
    `config/settings.yaml` で収集間隔やターゲットを設定できます。

## 🚀 使い方

### 1. 情報収集エージェントの実行
定期的に情報を収集し、通知を行います。
```bash
python src/main.py
```
※ 初回実行時は過去のニュースを取得し、データベースに保存します。

### 2. チャットで質問する
収集したデータに基づいて、AIと会話できます。
```bash
python src/chat.py
```
**例:**
> You: 最近のグッズ情報は？
> Bot: 2025年12月5日に「〇〇」のグッズ販売が開始されます...

## 📂 プロジェクト構成

```
.
├── config/             # 設定ファイル
├── src/
│   ├── collectors/     # スクレイピング・API収集ロジック
│   ├── processors/     # AI要約・重複排除ロジック
│   ├── integrations/   # Discord/Calendar連携
│   ├── storage/        # SQLite / ChromaDB (Vector Store)
│   ├── main.py         # 収集エージェントのエントリーポイント
│   └── chat.py         # チャットインターフェース
├── data.db             # 記事メタデータ用SQLite
├── chroma_db/          # ベクトル検索用データベース
└── requirements.txt
```

## 🛠️ 技術スタック
*   **Language**: Python
*   **Scraping**: Playwright, BeautifulSoup4
*   **AI/LLM**: OpenAI API, Google Gemini API
*   **Database**: SQLite, ChromaDB
*   **Scheduler**: APScheduler

## License
MIT
