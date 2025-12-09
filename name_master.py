"""
LangChain v1.0 取名大師
使用 LangChain 現代寫法創建一個取名大師應用
"""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

# 加載環境變量
load_dotenv()

# 檢查 API Key
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("錯誤: 未找到 OPENAI_API_KEY 環境變量")
    print("請創建 .env 文件並設置您的 OpenAI API Key")
    exit(1)

# 初始化 OpenAI 模型
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.7
)

# 創建提示詞模板（使用 LangChain v1.0 現代寫法）
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "你是一個取名大師，擅長根據不同風格和示例來創造名字。"),
    ("human", "請仿照示例{county}給出三個名字：比如男孩叫{boy}，女孩叫{girl}")
])

# 格式化提示詞
messages = prompt_template.format_messages(
    county='美國特色的',
    boy='John',
    girl='Jane'
)

# 打印格式化後的提示詞
print("=" * 50)
print("提示詞內容：")
print("=" * 50)
for msg in messages:
    print(f"{msg.type}: {msg.content}")
print()

# 調用模型生成名字
print("=" * 50)
print("AI 生成的名字：")
print("=" * 50)
response = llm.invoke(messages)
print(response.content)
