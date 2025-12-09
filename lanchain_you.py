from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 初始化 OpenAI 模型（自动从环境变量 OPENAI_API_KEY 读取）
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.7
)

# 使用 invoke 方法调用模型（最现代的写法）
response = llm.invoke("介紹一下你自已")

# 打印响应内容
print(response.content)
