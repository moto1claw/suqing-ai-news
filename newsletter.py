#!/usr/bin/env python3
"""
简报生成模块
"""

from datetime import datetime

def generate_newsletter(tweets):
    """生成每日简报"""
    
    newsletter = f"""# 🦞 AI 新闻简报

**日期**: {datetime.now().strftime('%Y-%m-%d')}
**来源**: Twitter

---

## 📰 今日 AI 热点 ({len(tweets)} 条)

"""
    
    for i, tweet in enumerate(tweets[:15], 1):
        content = tweet['content']
        # 清理内容
        content = content.replace('\n', ' ')[:300]
        newsletter += f"**{i}.** {content}...\n\n"
    
    newsletter += f"""

---

## 📊 简报说明

本简报由 🦞 SuQing 自动生成
基于 OpenClaw AI 助手

"""
    
    return newsletter

if __name__ == "__main__":
    test_tweets = [
        {"content": "这是一个测试推文内容 " * 5, "source": "Twitter"},
        {"content": "这是第二条测试推文 " * 5, "source": "Twitter"},
    ]
    print(generate_newsletter(test_tweets))
