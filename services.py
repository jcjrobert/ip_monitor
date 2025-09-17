import smtplib
import requests
import re
from email.mime.text import MIMEText
from email.header import Header
from typing import List, Optional

# 从 config.py 导入配置实例
from config import Settings

def get_public_ip(ip_services: List[str]) -> Optional[str]:
    """
    获取当前公网 IP 地址，依次尝试多个接口，并绕过系统代理。
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'
    }
    proxies_to_disable = {'http': None, 'https': None}

    for url in ip_services:
        try:
            response = requests.get(url, headers=headers, timeout=5, proxies=proxies_to_disable)
            if response.status_code == 200:
                ip_match = re.search(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})', response.text)
                if ip_match:
                    print(f"成功从 {url} 获取 IP 地址")
                    return ip_match.group(1).strip()
        except requests.RequestException as e:
            print(f"从 {url} 获取 IP 出错: {e}")
            continue
    
    print("所有 IP 服务都无法访问，获取 IP 失败。")
    return None

def send_email(settings: Settings, new_ip: str):
    """
    发送邮件通知。
    """
    message = MIMEText(f'您的公网 IP 地址已更新为: {new_ip}', 'plain', 'utf-8')
    message['From'] = Header(f"{settings.sender} <{settings.sender}>")
    message['To'] = Header(f"{settings.receiver} <{settings.receiver}>")
    message['Subject'] = Header('公网 IP 地址变更通知', 'utf-8')

    server = smtplib.SMTP_SSL(settings.mail_host, settings.mail_port)
    server.login(settings.mail_user, settings.mail_pass)
    server.sendmail(settings.sender, [settings.receiver], message.as_string())
    print("邮件已发送")