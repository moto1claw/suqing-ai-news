# 🦞 SuQing-AI-News - AI 新闻聚合器

> 基于 OpenClaw 的 Twitter AI 新闻自动聚合与每日简报生成器

## 功能

- 🤖 自动抓取 Twitter 上的 AI 相关热门推文
- 📊 每日自动生成 AI 新闻简报
- 📧 支持邮件发送简报
- 🔄 完全自动化运行

## 技术栈

- **OpenClaw**: AI 助手框架
- **Playwright**: 浏览器自动化
- **Python**: 主要开发语言
- **SMTP**: 邮件发送

## 项目结构

```
suqing-ai-news/
├── main.py              # 主程序
├── config.py            # 配置文件
├── scraper.py          # 推文抓取
├── newsletter.py       # 简报生成
├── sender.py           # 邮件发送
├── requirements.txt    # 依赖
├── README.md          # 说明文档
└── .env               # 环境变量
```

## 快速开始

1. 克隆项目
2. 配置环境变量
3. 运行 `python main.py`

## 配置项

- Twitter 搜索关键词
- 邮件发送配置
- 抓取间隔

---
*Built with ❤️ by SuQing 🦞*
