# LangChain v1.0 OpenAI Chatbot

一个使用 LangChain v1.0 和 OpenAI API 构建的简单命令行聊天机器人。

## 功能特点

- ✅ 使用 LangChain v1.0 最新 API
- ✅ 集成 OpenAI GPT 模型
- ✅ 流式输出（实时显示回复）
- ✅ 对话历史记忆
- ✅ 简单的命令行界面

## 安装步骤

### 1. 激活虚拟环境

在 Windows PowerShell 中：
```powershell
.\venv\Scripts\Activate.ps1
```

如果遇到执行策略限制，先运行：
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置 API Key

1. 复制 `.env.example` 文件并重命名为 `.env`：
   ```bash
   copy .env.example .env
   ```

2. 编辑 `.env` 文件，将 `your_api_key_here` 替换为您的实际 OpenAI API Key：
   ```
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```

   获取 API Key: https://platform.openai.com/api-keys

## 使用方法

运行程序：
```bash
python chatbot.py
```

在命令行中输入您的问题，聊天机器人会实时回复。输入 `exit`、`quit` 或 `bye` 退出程序。

## 示例对话

```
You: 你好，请介绍一下 Python
Bot: Python 是一种高级编程语言，由 Guido van Rossum 在 1991 年首次发布...

You: 它有什么特点？
Bot: Python 的主要特点包括：1. 简洁易读的语法...

You: exit
再见！
```

## 自定义配置

您可以在 `chatbot.py` 中修改以下配置：

- **模型选择**: 修改 `model="gpt-3.5-turbo"` 为其他模型（如 `gpt-4`）
- **温度参数**: 修改 `temperature=0.7`（范围 0-1，值越高越随机）
- **流式输出**: `streaming=True` 控制是否启用流式输出

## 依赖包

- `langchain>=1.0.0` - LangChain 核心库
- `langchain-openai>=0.2.0` - OpenAI 集成
- `python-dotenv>=1.0.0` - 环境变量管理
- `openai>=1.0.0` - OpenAI SDK

## 注意事项

- 确保您有有效的 OpenAI API Key
- API 调用会产生费用，请注意使用量
- 建议在虚拟环境中运行此项目
- 对话历史会保存在内存中，程序退出后不会持久化

## 故障排除

### 问题：找不到 OPENAI_API_KEY
**解决方案**: 确保已创建 `.env` 文件并正确设置了 API Key

### 问题：网络连接错误
**解决方案**: 检查网络连接，确保可以访问 OpenAI API

### 问题：API Key 无效
**解决方案**: 检查 API Key 是否正确，确保账户有足够的余额

## 许可证

本项目仅供学习和参考使用。
