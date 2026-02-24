#!/usr/bin/env python3
"""
邮件发送模块
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(to_email, subject, body, from_email, smtp_server, smtp_port):
    """发送邮件"""
    
    # 创建邮件
    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Subject'] = subject
    
    # 添加正文
    msg.attach(MIMEText(body, 'plain', 'utf-8'))
    
    # 创建 SSL 上下文
    context = ssl.create_default_context()
    
    # 发送邮件
    with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context) as server:
        # 获取密码 (需要从环境变量或配置文件读取)
        password = os.environ.get('EMAIL_PASSWORD', '')
        server.login(from_email, password)
        server.sendmail(from_email, to_email, msg.as_string())

if __name__ == "__main__":
    # 测试
    import os
    os.environ['EMAIL_PASSWORD'] = 'your_password_here'
    
    send_email(
        "test@example.com",
        "测试邮件",
        "这是一封测试邮件",
        "newopenclaw@126.com",
        "smtp.126.com",
        465
    )
    print("邮件发送成功!")
