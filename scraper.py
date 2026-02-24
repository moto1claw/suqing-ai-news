#!/usr/bin/env python3
"""
推文抓取模块
"""

from playwright.sync_api import sync_playwright
import json

PROFILE_DIR = "/Users/feng/Work/openclaw-chrome"
COOKIES_FILE = "/Users/feng/.openclaw/credentials/twitter-cookies.json"

def load_cookies():
    """加载 cookies"""
    with open(COOKIES_FILE, 'r') as f:
        cookies = json.load(f)
    
    fixed = []
    for c in cookies:
        ss = c.get('sameSite')
        if ss == 'no_restriction':
            ss = 'None'
        elif ss == 'lax':
            ss = 'Lax'
        nc = {
            'name': c['name'],
            'value': c['value'],
            'domain': c['domain'],
            'path': c['path'],
            'secure': c.get('secure', False),
            'httpOnly': c.get('httpOnly', False),
        }
        if ss:
            nc['sameSite'] = ss
        fixed.append(nc)
    return fixed

def scrape_ai_tweets(keywords, max_tweets=20):
    """抓取 AI 相关推文"""
    tweets = []
    
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        
        for ctx in browser.contexts:
            for page in ctx.pages:
                # 搜索关键词
                query = " OR ".join(keywords[:3])  # 取前3个关键词
                url = f"https://x.com/search?q={query.replace(' ', '%20')}&src=typed_query&f=live"
                
                page.goto(url, timeout=60000)
                page.wait_for_timeout(8000)
                
                # 滚动加载
                for _ in range(3):
                    page.evaluate("window.scrollBy(0, 1000)")
                    page.wait_for_timeout(1000)
                
                # 获取推文
                articles = page.query_selector_all('article[data-testid="tweet"]')
                
                for article in articles[:max_tweets]:
                    try:
                        text_elem = article.query_selector('div[data-testid="tweetText"]')
                        if text_elem:
                            text = text_elem.inner_text()
                            if len(text) > 50:  # 过滤太短的
                                tweets.append({
                                    "content": text[:500],
                                    "source": "Twitter"
                                })
                    except:
                        continue
                
                break  # 只处理第一个页面
        
        browser.close()
    
    return tweets

if __name__ == "__main__":
    tweets = scrape_ai_tweets(["AI", "OpenAI"], 10)
    for i, t in enumerate(tweets[:5], 1):
        print(f"{i}. {t['content'][:100]}...")
