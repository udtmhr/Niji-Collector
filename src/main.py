import logging
import time
import yaml
from apscheduler.schedulers.blocking import BlockingScheduler
from dotenv import load_dotenv

from collectors.nijisanji_official import NijisanjiCollector
from collectors.twitter_collector import TwitterCollector
from processors.deduplicator import Deduplicator
from processors.summarizer import Summarizer
from integrations.discord_notifier import DiscordNotifier
from storage.vector_store import VectorStore

from storage.db import Database

# Load config
load_dotenv("config/secrets.env")
with open("config/settings.yaml", "r") as f:
    config = yaml.safe_load(f)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def job():
    logger.info("Starting collection job...")
    
    # Initialize components
    niji_collector = NijisanjiCollector()
    # twitter_collector = TwitterCollector() # Pending API key
    deduplicator = Deduplicator()
    # summarizer = Summarizer()
    notifier = DiscordNotifier()
    db = Database()
    vector_store = VectorStore()

    # 1. Collect
    items = []
    items.extend(niji_collector.fetch_news())
    # items.extend(twitter_collector.fetch_tweets("nijisanji_app"))

    # 2. Filter New Items
    new_items = []
    for item in items:
        if db.add_news(item):
            new_items.append(item)
            # Add to Vector Store
            vector_store.add_item(item)
    
    if not new_items:
        logger.info("No new items found.")
        db.close()
        return

    logger.info(f"Found {len(new_items)} new items.")

    # 3. Deduplicate (if multiple sources)
    # unique_items = deduplicator.deduplicate(new_items) # Not strictly needed if DB handles uniqueness by URL

    # 4. Notify
    notifier.notify(new_items)
    
    db.close()
    logger.info("Job finished.")

def main():
    logger.info("Starting Nijisanji Oshi Info Collector")
    
    # Run once immediately
    job()

    # Schedule
    scheduler = BlockingScheduler()
    scheduler.add_job(job, 'interval', minutes=config['app']['update_interval_minutes'])
    
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        pass

if __name__ == "__main__":
    main()
