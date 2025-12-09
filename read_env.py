"""
读取并显示 .env 文件内容
"""
import os

def read_env_file():
    """读取 .env 文件"""
    env_path = ".env"
    
    print("=" * 60)
    print("读取 .env 文件")
    print("=" * 60)
    print()
    
    if not os.path.exists(env_path):
        print("✗ .env 文件不存在")
        print("\n提示: 请从 .env.example 复制并创建 .env 文件")
        return
    
    # 读取文件
    try:
        with open(env_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        lines = content.strip().split('\n')
        
        print(f"✓ 文件存在: {env_path}")
        print(f"✓ 文件大小: {len(content)} 字节")
        print(f"✓ 总行数: {len(lines)}")
        print()
        print("-" * 60)
        print("文件内容:")
        print("-" * 60)
        
        for i, line in enumerate(lines, 1):
            # 如果是 API Key 行，隐藏敏感信息
            if 'OPENAI_API_KEY' in line and '=' in line:
                parts = line.split('=', 1)
                if len(parts) == 2:
                    key, value = parts
                    value = value.strip()
                    if value and value != 'your_api_key_here':
                        # 只显示前8个和后4个字符
                        if len(value) > 12:
                            masked = value[:8] + '*' * (len(value) - 12) + value[-4:]
                        else:
                            masked = '*' * len(value)
                        print(f"{i:2d}: {key}={masked}")
                    else:
                        print(f"{i:2d}: {line}")
                else:
                    print(f"{i:2d}: {line}")
            else:
                print(f"{i:2d}: {line}")
        
        print("-" * 60)
        print()
        
        # 检查 API Key 是否已设置
        if 'OPENAI_API_KEY' in content:
            api_key_line = [line for line in lines if line.strip().startswith('OPENAI_API_KEY=')]
            if api_key_line:
                api_key_value = api_key_line[0].split('=', 1)[1].strip()
                if api_key_value and api_key_value != 'your_api_key_here':
                    print("✓ API Key 已设置")
                else:
                    print("⚠ API Key 未设置或仍为默认值")
            else:
                print("⚠ 未找到 OPENAI_API_KEY 配置")
        else:
            print("⚠ 未找到 OPENAI_API_KEY 配置")
        
    except Exception as e:
        print(f"✗ 读取文件时出错: {e}")

if __name__ == "__main__":
    read_env_file()
