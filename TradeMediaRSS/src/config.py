import os

class Config:
    RSS_FEEDS = [
        'https://www.foodingredientsfirst.com/feed',
        'https://www.beveragedaily.com/Feed',
        'https://www.nutraingredients.com/Feed',
        'https://www.bakeryandsnacks.com/Feed',
    ]
    
    MAX_ARTICLES_PER_FEED = 100
    
    TIMEOUT = 30
    
    USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    
    DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
    
    def __init__(self):
        os.makedirs(self.DATA_DIR, exist_ok=True)