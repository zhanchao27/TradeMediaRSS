import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from rss_fetcher import RSSFetcher
from article_extractor import ArticleExtractor
from config import Config
import json
from datetime import datetime

def main():
    print("=" * 60)
    print("TradeMediaRSS - 食品饮料媒体资讯抓取系统")
    print("=" * 60)
    
    config = Config()
    fetcher = RSSFetcher(config)
    extractor = ArticleExtractor()
    
    data_dir = os.path.join(os.path.dirname(__file__), 'data')
    os.makedirs(data_dir, exist_ok=True)
    
    print("\n[1/2] 获取 RSS 数据...")
    all_articles = fetcher.fetch_all()
    print(f"  总计获取：{len(all_articles)} 条\n")
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    raw_file = os.path.join(data_dir, f'rss_raw_{timestamp}.json')
    
    with open(raw_file, 'w', encoding='utf-8') as f:
        json.dump(all_articles, f, ensure_ascii=False, indent=2)
    
    print(f"  RSS 原始数据已保存：{raw_file}\n")
    
    print("[2/2] 提取文章正文 (前 5 篇演示)...")
    extracted_articles = []
    
    for i, article in enumerate(all_articles[:5]):
        if article.get('link'):
            print(f"  提取：`{article['link'][:60]}...`")
            try:
                full_article = extractor.extract(article['link'])
                if full_article:
                    extracted_articles.append(full_article)
                    print(f"    -> 提取到 {len(full_article.get('content', ''))} 字符")
                else:
                    extracted_articles.append(article)
            except Exception as e:
                print(f"    -> 提取失败：{e}")
                extracted_articles.append(article)
    
    extracted_file = os.path.join(data_dir, f'articles_extracted_{timestamp}.json')
    with open(extracted_file, 'w', encoding='utf-8') as f:
        json.dump(extracted_articles, f, ensure_ascii=False, indent=2)
    
    print(f"\n  提取文章已保存：{extracted_file}\n")
    print("=" * 60)
    print("完成!")

if __name__ == '__main__':
    main()