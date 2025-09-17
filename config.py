from pydantic import Field, BaseModel, field_validator
from pathlib import Path
from dotenv import dotenv_values

class Settings(BaseModel):
    """
    应用配置模型，使用 Pydantic 进行类型校验和管理
    """
    # 邮件配置
    mail_host: str = Field(alias='MAIL_HOST')
    mail_port: int = Field(alias='MAIL_PORT')
    mail_user: str = Field(alias='MAIL_USER')
    mail_pass: str = Field(alias='MAIL_PASS')
    sender: str = Field(alias='SENDER')
    receiver: str = Field(alias='RECEIVER')

    # IP 文件配置
    ip_file_path: str = Field(alias='IP_FILE_PATH')

    # IP 服务配置
    ip_services: list[str] = Field(alias='IP_SERVICES')

    @field_validator("ip_services", mode='before')
    @classmethod
    def split_str(cls, v: str) -> list[str]:
        if isinstance(v, str):
            # 按逗号分割，并移除每个元素前后的空白字符
            return [item.strip() for item in v.split(',')]
        return v

# 创建一个全局可用的配置实例
path = Path(__file__).parent / ".env"
settings = Settings.model_validate(dotenv_values(str(path)))

# 示例: 打印加载的配置以供调试
if __name__ == '__main__':
    print("--- Loaded Configuration ---")
    print(f"SMTP Host: {settings.mail_host}")
    print(f"SMTP Port: {settings.mail_port}")
    print(f"Receivers: {settings.receiver}")
    print(f"IP Services: {settings.ip_services}")
    print("--------------------------")