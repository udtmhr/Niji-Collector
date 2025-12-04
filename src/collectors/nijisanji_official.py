import requests
from bs4 import BeautifulSoup
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class NijisanjiCollector:
    BASE_URL = "https://www.nijisanji.jp"
    NEWS_URL = "https://www.nijisanji.jp/news"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36"
        })

    def fetch_news(self, limit=5):
        """
        Fetch latest news from Nijisanji official website using Playwright.
        """
        logger.info("Fetching news from Nijisanji official site with Playwright...")
        from playwright.sync_api import sync_playwright
        
        news_items = []
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                page.goto(self.NEWS_URL, wait_until="domcontentloaded")
                
                # Wait for the news items to appear
                try:
                    page.wait_for_selector('a[class*="newsItemContainer"]', timeout=10000)
                except Exception:
                    logger.warning("Timeout waiting for news items.")
                
                # Get the HTML content after JS execution
                html = page.content()
                browser.close()
                
                soup = BeautifulSoup(html, 'html.parser')
                
                # Use partial class match for robustness against hash changes
                articles = soup.select('a[class*="newsItemContainer"]', limit=limit)
                
                for item in articles:
                    # Title is usually in a <p> tag
                    title_tag = item.find('p')
                    
                    # Date is in a nested div. Based on inspection: div > div
                    date_text = ""
                    date_divs = item.select('div')
                    for div in date_divs:
                        text = div.get_text(strip=True)
                        if len(text) >= 8 and text[0].isdigit() and '.' in text:
                            date_text = text
                            break
                    
                    if title_tag:
                        link = item.get('href')
                        if link and not link.startswith('http'):
                            link = self.BASE_URL + link
                            
                        news_items.append({
                            'source': 'nijisanji_official',
                            'title': title_tag.get_text(strip=True),
                            'date': date_text or datetime.now().strftime('%Y-%m-%d'),
                            'url': link,
                            'content': '' # Content would require visiting the detail page
                        })
            
            return news_items

        except Exception as e:
            logger.error(f"Error fetching news: {e}")
            return []

    def fetch_schedule(self):
        # Schedule scraping is complex as it might be dynamic (JS rendered).
        # For now, we'll focus on News.
        pass

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    collector = NijisanjiCollector()
    news = collector.fetch_news()
    print(news)
