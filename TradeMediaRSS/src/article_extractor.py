import requests
from bs4 import BeautifulSoup
from typing import Optional, Dict

class ArticleExtractor:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
    
    def extract(self, url: str) -> Optional[Dict]:
        try:
            response = requests.get(url, headers=self.headers, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            title = self._extract_title(soup)
            content = self._extract_content(soup)
            image = self._extract_image(soup, url)
            
            return {
                'title': title,
                'link': url,
                'content': content,
                'image': image,
                'summary': content[:200] + '...' if len(content) > 200 else content
            }
            
        except Exception as e:
            print(f"    提取失败 {url}: {e}")
            return None
    
    def _extract_title(self, soup: BeautifulSoup) -> str:
        title = soup.find('h1')
        if title:
            return title.get_text(strip=True)
        return ''
    
    def _extract_content(self, soup: BeautifulSoup) -> str:
        content_divs = soup.find_all(['p', 'div'])
        paragraphs = []
        
        for div in content_divs:
            text = div.get_text(strip=True)
            if len(text) > 50:
                paragraphs.append(text)
        
        return '\n\n'.join(paragraphs[:20])
    
    def _extract_image(self, soup: BeautifulSoup, url: str) -> str:
        og_image = soup.find('meta', property='og:image')
        if og_image and og_image.get('content'):
            return og_image['content']
        
        twitter_image = soup.find('meta', attrs={'name': 'twitter:image'})
        if twitter_image and twitter_image.get('content'):
            return twitter_image['content']
        
        return f'https://picsum.photos/800/450?random={hash(url) % 1000}'