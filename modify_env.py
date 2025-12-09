"""
修改 .env 文件的工具脚本
"""
import os
import sys

def read_env_file():
    """读取 .env 文件内容"""
    env_path = ".env"
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            return f.read()
    return None

def write_env_file(content):
    """写入 .env 文件"""
    env_path = ".env"
    with open(env_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✓ .env 文件已更新")

def show_current_env():
    """显示当前 .env 文件内容"""
    content = read_env_file()
    if content:
        print("当前 .env 文件内容:")
        print("-" * 50)
        lines = content.strip().split('\n')
        for line in lines:
            if 'OPENAI_API_KEY' in line and '=' in line:
                key, value = line.split('=', 1)
                if value.strip() and value.strip() != 'your_api_key_here':
                    # 隐藏敏感信息
                    masked = value[:8] + '*' * max(0, len(value) - 12) + value[-4:] if len(value) > 12 else '*' * len(value)
                    print(f"{key}={masked}")
                else:
                    print(line)
            else:
                print(line)
        print("-" * 50)
        return content
    else:
        print("✗ .env 文件不存在")
        return None

def modify_api_key(new_key):
    """修改 API Key"""
    content = read_env_file()
    
    if content:
        lines = content.strip().split('\n')
        updated = False
        new_lines = []
        
        for line in lines:
            if line.strip().startswith('OPENAI_API_KEY='):
                new_lines.append(f"OPENAI_API_KEY={new_key}")
                updated = True
            elif line.strip() and not line.strip().startswith('#'):
                new_lines.append(line)
        
        if not updated:
            # 如果没有找到 OPENAI_API_KEY，添加它
            new_lines.append(f"OPENAI_API_KEY={new_key}")
        
        new_content = '\n'.join(new_lines)
        if not new_content.endswith('\n'):
            new_content += '\n'
        
        write_env_file(new_content)
        print(f"✓ API Key 已更新")
    else:
        # 创建新的 .env 文件
        new_content = f"# OpenAI API 配置\nOPENAI_API_KEY={new_key}\n"
        write_env_file(new_content)
        print(f"✓ 已创建新的 .env 文件并设置 API Key")

if __name__ == "__main__":
    print("=" * 50)
    print("修改 .env 文件")
    print("=" * 50)
    print()
    
    # 显示当前内容
    show_current_env()
    print()
    
    # 提示用户输入
    print("请输入您的 OpenAI API Key (输入 'skip' 跳过):")
    api_key = input("OPENAI_API_KEY: ").strip()
    
    if api_key.lower() == 'skip':
        print("已跳过修改")
        sys.exit(0)
    
    if not api_key:
        print("✗ API Key 不能为空")
        sys.exit(1)
    
    # 修改 API Key
    modify_api_key(api_key)
    print()
    print("修改完成！")
