# Telegram Bot (Python)

基于 `python-telegram-bot` 的 polling 机器人，当前提供 4 个业务命令：

- `/calc`：安全计算表达式
- `/text2img`：文本渲染为 PNG 图片
- `/screenshot`：发送当前电脑截图
- `/machinestate`：输出当前机器与机器人进程运行状态

## 项目结构

```text
xinghe_milu_bot/
├─ bot/
│  ├─ handlers/                 # 指令层：参数解析、输入校验、回复
│  │  ├─ basic.py
│  │  ├─ calc.py
│  │  ├─ text2img.py
│  │  ├─ screenshot.py
│  │  └─ status.py
│  ├─ services/                 # 业务层：纯逻辑与系统调用
│  │  ├─ calculator.py
│  │  ├─ image_renderer.py
│  │  ├─ screenshot_capture.py
│  │  └─ system_status.py
│  ├─ config.py                 # 配置读取与命令开关
│  └─ main.py                   # 入口、命令注册、菜单同步
├─ config/
│  ├─ config.toml               # 本地实际配置（已加入 .gitignore）
│  └─ config.example.toml       # 提交到仓库的配置模板
├─ tests/
│  ├─ test_calculator.py
│  ├─ test_image_renderer.py
│  ├─ test_screenshot_capture.py
│  ├─ test_system_status.py
│  └─ test_config.py
├─ .env.example                 # 环境变量模板（可提交）
├─ requirements.txt
└─ README.md
```

## 依赖安装

建议 Python 3.11+（当前代码已验证 Python 3.14 兼容）。

### 推荐：使用 venv（默认开发方式）

Windows PowerShell：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Windows CMD：

```bat
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

Linux / macOS（bash/zsh）：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

激活后启动机器人：

```bash
python -m bot.main
```

退出 venv（Windows/Linux/macOS 通用）：

```bash
deactivate
```

如果你不使用 venv，也可以直接安装依赖：`pip install -r requirements.txt`。

依赖说明：

- `python-telegram-bot`：Bot API 与 polling
- `Pillow`：文本转图、截图编码
- `psutil`：系统状态采集
- `pytest`：测试

## 配置说明

配置读取逻辑：

1. 先读取 `config/config.toml`
2. 若环境变量 `BOT_TOKEN` 存在，则覆盖文件中的 token

示例配置（`config/config.example.toml`）：

```toml
[telegram]
bot_token = "YOUR_TELEGRAM_BOT_TOKEN"

[commands]
start = true
help = true
calc = true
text2img = true
screenshot = true
machinestate = true
```

命令开关说明：

- `commands.<name> = false` 会同时影响两处：
1. 不注册该 `CommandHandler`
2. 不出现在 Telegram 命令菜单（`setMyCommands`）

例如只禁用截图命令：

```toml
[commands]
screenshot = false
```

环境变量启动示例：

Windows CMD:

```bat
set BOT_TOKEN=你的真实token
python -m bot.main
```

PowerShell:

```powershell
$env:BOT_TOKEN="你的真实token"
python -m bot.main
```

## 启动

```bash
python -m bot.main
```

说明：

- 启动时会调用 `setMyCommands` 同步命令菜单。
- 仅允许同一个 token 跑一个 polling 实例，多开会触发 Telegram `409 Conflict`。

## 命令示例

- `/calc (1+2.5)*3`
- `/calc sin(pi/2)+sqrt(9)`
- `/calc pow(2,3)+round(2.345,2)`
- `/text2img 你好，银河迷路了`
- `/screenshot`
- `/machinestate`

## 测试

```bash
pytest -q
```

当前测试覆盖：

- 计算器白名单能力与异常路径
- 文本转图输出
- 截图成功与失败路径
- 系统状态报告结构
- 配置读取与命令开关解析

## 安全与提交建议

- 不要把真实 token 写入仓库文件。
- `config/config.toml` 已在 `.gitignore` 中忽略。
- 使用 `config/config.example.toml` 与 `.env.example` 作为模板分发。

## 文档维护硬约束

- 每次修改代码（含功能、命令、配置、依赖、测试）时，必须同步检查并更新：`README.md` 与 `.github/copilot-instructions.md`。
- 必须保证文档与代码完全一致：
1. 命令列表与示例
2. 配置字段与默认行为
3. 项目结构与关键文件
4. 测试范围与执行方式
- 禁止“代码已改但文档未更新”或“文档描述超前于代码实现”的提交。
