#!/usr/bin/env python3
"""
SuQing AI News - Twitter AI 新闻聚合器
自动抓取 AI 相关推文并生成每日简报
"""

import json
import os
from datetime import datetime
from scraper import scrape_ai_tweets
from newsletter import generate_newsletter
from sender import send_email

# 配置
CONFIG = {
    "keywords": [
        "AI", "Artificial Intelligence", "Machine Learning",
        "OpenAI", "Claude", "GPT", "LLM", "AI agent"
    ],
    "max_tweets": 20,
    "email_to": ["591003@qq.com"],
    "email_from": "newopenclaw@126.com",
    "smtp_server": "smtp.126.com",
    "smtp_port": 465,
}

def main():
    print("🦞 SuQing AI News 启动...")
    print(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    
    # 1. 抓取推文
    print("\n📥 抓取 AI 新闻...")
    tweets = scrape_ai_tweets(CONFIG["keywords"], CONFIG["max_tweets"])
    print(f"✅ 获取到 {len(tweets)} 条推文")
    
    if not tweets:
        print("❌ 没有获取到推文")
        return
    
    # 2. 生成简报
    print("\n📝 生成每日简报...")
    newsletter = generate_newsletter(tweets)
    print(f"✅ 简报生成完成 ({len(newsletter)} 字)")
    
    # 3. 发送邮件
    print("\n📧 发送邮件...")
    subject = f"🦞 AI 新闻简报 - {datetime.now().strftime('%Y-%m-%d')}"
    for email_to in CONFIG["email_to"]:
        try:
            send_email(
                email_to,
                subject,
                newsletter,
                CONFIG["email_from"],
                CONFIG["smtp_server"],
                CONFIG["smtp_port"]
            )
            print(f"✅ 已发送到 {email_to}")
        except Exception as e:
            print(f"❌ 发送到 {email_to} 失败: {e}")
    
    print("\n🎉 完成!")

if __name__ == "__main__":
    main()
