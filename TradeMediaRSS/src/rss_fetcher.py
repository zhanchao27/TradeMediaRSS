import feedparser
import requests
from typing import List, Dict
from config import Config

class RSSFetcher:
    def __init__(self, config: Config):
        self.config = config
        
    def fetch_feed(self, url: str) -> List[Dict]:
        headers = {'User-Agent': self.config.USER_AGENT}
        
        try:
            response = requests.get(url, headers=headers, timeout=self.config.TIMEOUT)
            response.raise_for_status()
            
            feed = feedparser.parse(response.content)
            
            articles = []
            for entry in feed.entries[:self.config.MAX_ARTICLES_PER_FEED]:
                article = {
                    'title': entry.get('title', ''),
                    'link': entry.get('link', ''),
                    'published': entry.get('published', ''),
                    'summary': entry.get('summary', ''),
                    'source': feed.feed.get('title', 'Unknown')
                }
                articles.append(article)
            
            return articles
            
        except Exception as e:
            print(f"  获取 {url} 失败：{e}")
            return []
    
    def fetch_all(self) -> List[Dict]:
        all_articles = []
        
        for feed_url in self.config.RSS_FEEDS:
            print(f"  获取：{feed_url}")
            articles = self.fetch_feed(feed_url)
            all_articles.extend(articles)
            print(f"    -> {len(articles)} 条")
        
        return all_articles