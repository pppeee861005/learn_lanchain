"""
LangChain v1.0 OpenAI Chatbot
一个简单的命令行聊天机器人，使用 LangChain v1.0 和 OpenAI API
"""

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
import os
import sys

# 加载环境变量
load_dotenv()

# 检查 API Key 是否设置
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("错误: 未找到 OPENAI_API_KEY 环境变量")
    print("请创建 .env 文件并设置您的 OpenAI API Key")
    print("参考 .env.example 文件")
    sys.exit(1)

# 验证 API Key 格式
api_key = api_key.strip()
if not api_key.startswith("sk-"):
    print("警告: API Key 格式可能不正确（应以 'sk-' 开头）")
elif len(api_key) < 20:
    print("警告: API Key 长度似乎太短")
elif "*" in api_key or "your_" in api_key.lower():
    print("错误: API Key 包含占位符字符，请使用真实的 API Key")
    print("请检查 .env 文件中的 OPENAI_API_KEY 设置")
    sys.exit(1)

# 初始化 OpenAI 模型
# ChatOpenAI 会自动从环境变量 OPENAI_API_KEY 读取 API Key
model = ChatOpenAI(
    model="gpt-3.5-turbo",  # 可以使用 gpt-4 或其他模型
    streaming=False,
    temperature=0.7
)

# 消息历史记录
messages = []

def main():
    """主程序循环"""
    print("=" * 50)
    print("LangChain v1.0 OpenAI Chatbot")
    print("输入 'exit', 'quit' 或 'bye' 退出程序")
    print("=" * 50)
    print()
    
    while True:
        try:
            # 获取用户输入
            user_input = input("You: ").strip()
            
            # 检查退出命令
            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("\n再见！")
                break
            
            # 忽略空输入
            if not user_input:
                continue
            
            # 添加用户消息到历史
            messages.append(HumanMessage(content=user_input))
            
            # 获取响应（非流式）
            print("Bot: ", end="", flush=True)
            response = model.invoke(messages)
            
            # 输出完整响应
            if hasattr(response, 'content'):
                print(response.content)
            elif hasattr(response, 'text'):
                print(response.text)
            else:
                print(str(response))
            
            print()  # 额外空行，提高可读性
            
            # 添加 AI 响应到历史
            if isinstance(response, AIMessage):
                messages.append(response)
            else:
                content = response.content if hasattr(response, 'content') else (response.text if hasattr(response, 'text') else str(response))
                messages.append(AIMessage(content=content))
                
        except KeyboardInterrupt:
            print("\n\n程序被用户中断")
            break
        except Exception as e:
            error_msg = str(e)
            print(f"\n错误: {error_msg}")
            
            # 提供更详细的错误信息
            if "invalid_api_key" in error_msg.lower() or "401" in error_msg:
                print("\n⚠️  API Key 验证失败！")
                print("可能的原因：")
                print("  1. API Key 不正确或已过期")
                print("  2. API Key 格式错误（应包含 'sk-' 前缀）")
                print("  3. .env 文件中的 API Key 包含占位符或特殊字符")
                print("\n请检查：")
                print("  - 确认 .env 文件中的 OPENAI_API_KEY 设置正确")
                print("  - 访问 https://platform.openai.com/account/api-keys 获取有效的 API Key")
            elif "network" in error_msg.lower() or "timeout" in error_msg.lower():
                print("\n⚠️  网络连接问题！")
                print("请检查您的网络连接是否正常")
            else:
                print("请检查您的 API Key 是否正确，以及网络连接是否正常")
            continue

if __name__ == "__main__":
    main()
