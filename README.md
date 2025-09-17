# Public IP Monitor (公网 IP 监控脚本)

这是一个运行于 Windows 平台的 Python 脚本，旨在帮助拥有动态公网 IP（例如家庭宽带）的用户监控其 IP 地址的变化。当检测到公网 IP 发生变更时，脚本会自动发送邮件通知，确保用户能及时获取到最新的 IP 地址。

## ✨ 主要功能

- **自动获取公网 IP**：通过调用多个国内可靠的 IP 查询服务，确保高可用性。
- **智能 IP 比较**：只在 IP 地址确实发生变化时才发送通知，避免不必要的骚扰。
- **邮件通知**：当 IP 变更时，立即通过指定的邮箱发送通知邮件，告知新的 IP 地址。
- **绕过系统代理**：在获取 IP 时会主动绕过系统代理（如 Clash, V2RayN 等），确保获取到的是真实的家庭宽带 IP 而非代理服务器 IP。
- **配置与代码分离**：所有配置项均存储在 `.env` 文件中，方便修改且不暴露敏感信息。
- **健壮的配置管理**：使用 `Pydantic` 进行配置加载和验证，确保配置的正确性。
- **定时任务**：可以方便地与 Windows 任务计划程序集成，实现无人值守的自动化监控。

## 📂 项目结构

```txt
ip_monitor/
├── .env              # 存储所有配置信息 (需手动创建)
├── requirements.txt  # 项目依赖库
├── config.py         # 使用 Pydantic 加载和管理配置
├── services.py       # 封装获取IP和发送邮件等服务
└── main.py           # 程序主入口和核心逻辑
```

## 🚀 快速开始

### 1. 环境准备

- 确保你的 Windows 系统已经安装了 [Python 3.9+](https://www.python.org/downloads/)。
- 在安装 Python 时，请务必勾选 **"Add Python to PATH"** 选项。

### 2. 下载与安装

首先，将项目文件下载或克隆到本地。

然后，在项目根目录 (`ip_monitor/`) 下打开命令提示符 (CMD) 或 PowerShell，运行以下命令安装所需的依赖库：

```bash
pip install -r requirements.txt
```

### 3. 进行配置

1. 在项目根目录下，复制 `.env.example` 或者手动创建一个名为 `.env` 的文件。
2. 打开 `.env` 文件，根据你的实际情况填写以下信息：

    ```ini
    # --- 邮件配置 ---
    # SMTP服务器地址
    MAIL_HOST=smtp.qq.com
    # SMTP服务器端口 (SSL)
    MAIL_PORT=465
    # 发件人邮箱地址
    MAIL_USER=your_sender@qq.com
    # 邮箱授权码 (不是登录密码！)
    MAIL_PASS=your_app_password
    # 发件人地址 (通常与MAIL_USER相同)
    SENDER=your_sender@qq.com
    # 收件人邮箱
    RECEIVERS=receiver1@example.com

    # --- IP 文件配置 ---
    # 用于存储上一次IP地址的文件名
    IP_FILE_PATH=current_ip.txt

    # --- IP 服务配置 ---
    # 获取公网IP的API地址列表
    IP_SERVICES=https://myip.ipip.net/, https://ddns.oray.com/checkip, https://ip.3322.net/
    ```

    > **如何获取邮箱授权码？**
    >
    > - **QQ邮箱**: 登录邮箱 -> 设置 -> 账户 -> 开启 "POP3/IMAP/SMTP..." 服务 -> 生成授权码。
    > - **163邮箱**: 登录邮箱 -> 设置 -> 客户端授权密码 -> 开启并设置授权码。
    > - 其他邮箱请参考其官方帮助文档。

### 4. 手动运行测试

配置完成后，可以先手动运行一次脚本来测试所有功能是否正常。

```bash
python main.py
```

如果配置无误，你将看到控制台输出当前的 IP 信息。如果 IP 是首次记录或发生了变化，你的收件邮箱应该会收到一封通知邮件。

## ⏰ 设置 Windows 定时任务

为了实现自动化监控，你需要将此脚本添加为 Windows 的定时任务。

1. **打开任务计划程序**：
    - 按 `Win + R`，输入 `taskschd.msc` 并回车。

2. **创建基本任务**：
    - 在右侧“操作”面板中，点击“创建基本任务...”。
    - **名称**: `IP Monitor` (或任何你喜欢的名称)
    - **描述**: `定时监控公网IP地址变更并发送邮件通知`
    - 点击“下一步”。

3. **设置触发器**：
    - 选择任务的执行频率，例如选择“每天”。
    - 设置一个起始时间。
    - 为了实现更高频率的监控（例如每小时一次），你可以在创建完成后，右键点击任务 -> 属性 -> 触发器 -> 编辑 -> 在“高级设置”中勾选“重复任务间隔”，并设置为“1 小时”，持续时间为“无限期”。
    - 点击“下一步”。

4. **设置操作**：
    - 选择“启动程序”，点击“下一步”。
    - **程序或脚本**: 填入你的 `pythonw.exe` 的**完整路径**。
        > *不确定路径？* 在命令提示符中运行 `where pythonw` 即可找到。
        >
        > 示例: `C:\Users\YourUser\AppData\Local\Programs\Python\Python39\pythonw.exe`
    - **添加参数 (可选)**: 填入 `main.py` 脚本的**完整路径**。
        > 示例: `D:\my_projects\ip_monitor\main.py`
    - **起始于 (可选)**: **(非常重要!)** 填入 `main.py` 脚本所在的**文件夹路径**。
        > 这可以确保脚本能正确地读写 `.env` 和 `current_ip.txt` 文件。
        >
        > 示例: `D:\my_projects\ip_monitor`

5. **完成设置**：
    - 检查摘要信息，点击“完成”。

现在，Windows 将根据你的设置，定时在后台自动运行此监控脚本。

## 📄 许可

本项目采用 [MIT License](https://opensource.org/licenses/MIT) 许可。
