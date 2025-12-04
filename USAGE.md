# Usage Guide

## Prerequisites
1. **API Keys**:
   - OpenAI API Key (or Gemini) for summarization and chat.
   - Discord Webhook URL for notifications.
   - Google Calendar Credentials (optional, for calendar integration).
   - Twitter API Key (optional).

   Add these to `config/secrets.env`.

2. **Dependencies**:
   ```bash
   pip install -r requirements.txt
   python -m playwright install chromium
   ```

## Running the Collector
To start the automated collection loop (runs every hour by default):
```bash
python src/main.py
```
This will:
- Scrape Nijisanji official news.
- Save new items to `data.db` and `chroma_db`.
- Send notifications to Discord.

## Chatting with History
To query the collected information:
```bash
python src/chat.py
```
Type your question (e.g., "最近のイベントは？") and the bot will answer based on the collected news.

## Configuration
Edit `config/settings.yaml` to change the update interval or target users.
