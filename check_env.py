import os

path = ".env"
if os.path.exists(path):
    print("✓ .env 文件存在")
    print("\n文件内容:")
    print("-" * 50)
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    # 隐藏 API Key 的敏感部分
    lines = content.strip().split('\n')
    for line in lines:
        if 'OPENAI_API_KEY' in line:
            if '=' in line:
                key, value = line.split('=', 1)
                if value.strip() and value.strip() != 'your_api_key_here':
                    # 只显示前8个字符和后4个字符
                    masked = value[:8] + '*' * (len(value) - 12) + value[-4:] if len(value) > 12 else '*' * len(value)
                    print(f"{key}={masked}")
                else:
                    print(line)
            else:
                print(line)
        else:
            print(line)
    print("-" * 50)
    
    # 检查 API Key 是否已设置
    if 'OPENAI_API_KEY' in content and 'your_api_key_here' not in content:
        api_key = content.split('OPENAI_API_KEY=')[1].split('\n')[0].strip()
        if api_key:
            print("\n✓ API Key 已设置")
        else:
            print("\n✗ API Key 为空")
    else:
        print("\n✗ API Key 未设置或仍为默认值")
else:
    print("✗ .env 文件不存在")
    print("\n请从 .env.example 复制并创建 .env 文件")
