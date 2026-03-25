# xinghe_milu_bot 的 Copilot 指南

## 项目概览
- 技术栈：`python-telegram-bot`（polling 模式）+ `Pillow` + `psutil`。
- 当前业务命令：`/calc`、`/text2img`、`/screenshot`、`/machinestate`。
- 交互风格保持“命令 + 参数”的同步回复，不做复杂会话状态管理。

## 架构与职责边界
- 入口在 `bot/main.py`：
	- `build_app()` 负责读取配置、按开关注册命令、构建菜单。
	- `_post_init` 调用 `set_my_commands`，菜单内容来自 `app.bot_data["menu_commands"]`。
- 处理层在 `bot/handlers/`：
	- 只做 `context.args` 解析、输入校验、调用 service、返回用户文案。
- 服务层在 `bot/services/`：
	- `calculator.py`：AST 白名单计算。
	- `image_renderer.py`：文本渲染 PNG。
	- `screenshot_capture.py`：屏幕截图 PNG。
	- `system_status.py`：系统状态采集与文本报告。

## 配置与运行约定
- 配置集中在 `bot/config.py`：
	- `BOT_TOKEN` 环境变量优先于 `config/config.toml`。
	- `[commands]` 开关控制命令是否注册，并同时影响 Telegram 菜单显示。
- 命令开关键名必须在 `KNOWN_COMMANDS` 内且值为布尔值。
- Python 3.14 下必须保留 `asyncio.set_event_loop(asyncio.new_event_loop())` 后再 `run_polling()`。
- 同一个 token 只能有一个 polling 实例，否则会出现 `409 Conflict`。

## 功能边界（必须遵守）
- 计算器只允许安全 AST 节点，禁止 `eval`/`exec` 和白名单外调用。
- 允许函数调用仅限 `ast.Name` 且在 `ALLOWED_FUNCTIONS`（如 `sin/sqrt/log/pow`）。
- 文本转图优先 Windows 字体路径，找不到时回退 PIL 默认字体。
- 截图功能依赖运行环境图形能力，失败时返回“截图失败: ...”。

## 开发流程
- 默认使用项目内 `.venv` 进行开发与测试，优先在虚拟环境中执行安装、启动和 pytest。
- 安装依赖：`pip install -r requirements.txt`
- 启动：`python -m bot.main`
- 测试：`pytest -q`

## 文档一致性硬约束
- 任何代码、配置、命令、依赖、测试范围发生变化时，必须在同一次提交内同步更新 `README.md` 与本文件。
- 合并前必须逐项核对：功能列表、命令示例、配置示例、项目结构、测试说明与实际代码一致，不允许遗漏。
- 若本次改动不需要更新文档，提交说明中必须明确写出“不需要更新的原因”，并能被代码现状直接验证。

## 测试策略
- 改 service 优先补对应 service 测试：
	- `tests/test_calculator.py`
	- `tests/test_image_renderer.py`
	- `tests/test_screenshot_capture.py`
	- `tests/test_system_status.py`
	- `tests/test_config.py`
- 仅当 handler 逻辑变化时再补 handler 级测试。

## 新增命令标准步骤
1. 在 `bot/services/` 实现可复用逻辑（若有非 trivial 逻辑）。
2. 在 `bot/handlers/<feature>.py` 增加 handler。
3. 在 `bot/main.py` 的 `COMMAND_SPECS` 增加命令元组。
4. 在 `bot/config.py` 的 `KNOWN_COMMANDS` 增加开关键名。
5. 更新 `bot/handlers/basic.py` 的帮助映射、README、本文件和对应 pytest。
