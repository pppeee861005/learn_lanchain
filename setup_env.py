"""
快速设置 .env 文件的脚本
使用方法: python setup_env.py YOUR_API_KEY
"""
import os
import sys

def setup_env(api_key=None):
    """设置 .env 文件"""
    env_path = ".env"
    
    # 如果提供了 API Key，直接设置
    if api_key:
        content = f"# OpenAI API 配置\n# 请将 your_api_key_here 替换为您的实际 OpenAI API Key\n# 获取 API Key: https://platform.openai.com/api-keys\n\nOPENAI_API_KEY={api_key}\n"
        with open(env_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"✓ .env 文件已创建/更新")
        print(f"✓ API Key 已设置: {api_key[:8]}...{api_key[-4:]}")
        return
    
    # 否则显示当前状态
    if os.path.exists(env_path):
        print("当前 .env 文件存在")
        with open(env_path, "r", encoding="utf-8") as f:
            content = f.read()
        if "OPENAI_API_KEY" in content:
            print("API Key 已设置")
        else:
            print("API Key 未设置")
    else:
        print(".env 文件不存在")
        print("\n使用方法:")
        print("  python setup_env.py YOUR_API_KEY")
        print("\n或者手动创建 .env 文件，内容如下:")
        print("  OPENAI_API_KEY=your_api_key_here")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        api_key = sys.argv[1]
        setup_env(api_key)
    else:
        setup_env()
