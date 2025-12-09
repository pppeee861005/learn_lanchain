
import openai
from dotenv import load_dotenv
import os

# 加载环境变量
load_dotenv()

# 设置 OpenAI API Key
openai.api_key = os.getenv("OPENAI_API_KEY")

# 检查 API Key 是否设置
if not openai.api_key:
    print("错误: 未找到 OPENAI_API_KEY 环境变量")
    print("请创建 .env 文件并设置您的 OpenAI API Key")
    exit(1)

# 准备消息（使用正确的格式：列表包含字典）
messages = [
    {'role': 'user', 'content': '介紹一下你自已'}
]

# 调用 OpenAI API
res = openai.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=messages
)

# 打印响应
print(res.choices[0].message.content)