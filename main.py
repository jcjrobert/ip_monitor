import os
from typing import Optional

# 从 config.py 导入配置实例
from config import settings
# 从 services.py 导入服务函数
from services import get_public_ip, send_email

def get_last_ip(file_path: str) -> Optional[str]:
    """从文件中读取上次记录的 IP 地址"""
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            return f.read().strip()
    return None

def save_current_ip(file_path: str, ip: str):
    """将当前 IP 地址保存到文件"""
    with open(file_path, 'w') as f:
        f.write(ip)

def run_monitor():
    """主监控逻辑"""
    print("--- 开始执行 IP 监控 ---")
    current_ip = get_public_ip(settings.ip_services)
    
    if not current_ip:
        print("无法获取当前公网 IP，脚本退出。")
        return

    last_ip = get_last_ip(settings.ip_file_path)

    print(f"当前 IP: {current_ip}")
    print(f"上次 IP: {last_ip}")

    if current_ip != last_ip:
        print("IP 地址已变更，准备发送邮件...")
        send_email(settings, current_ip)
        save_current_ip(settings.ip_file_path, current_ip)
        print(f"新 IP {current_ip} 已保存。")
    else:
        print("IP 地址未变更。")
    print("--- 监控执行完毕 ---\n")

if __name__ == "__main__":
    # 将工作目录切换到脚本所在目录，确保文件读写路径正确
    # 这对于 Windows 任务计划程序尤其重要
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    run_monitor()