import os
import sys

# 设置输出编码
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

env_path = ".env"

print("=" * 60)
print("读取 .env 文件")
print("=" * 60)
print()

if not os.path.exists(env_path):
    print("✗ .env 文件不存在")
    sys.exit(1)

try:
    with open(env_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.strip().split('\n')
    
    print(f"✓ 文件存在")
    print(f"✓ 文件大小: {len(content)} 字节")
    print(f"✓ 总行数: {len(lines)}")
    print()
    print("-" * 60)
    print("文件内容:")
    print("-" * 60)
    
    for i, line in enumerate(lines, 1):
        if 'OPENAI_API_KEY' in line and '=' in line:
            parts = line.split('=', 1)
            if len(parts) == 2:
                key, value = parts
                value = value.strip()
                if value and value != 'your_api_key_here' and len(value) > 12:
                    masked = value[:8] + '*' * (len(value) - 12) + value[-4:]
                    print(f"{i:2d}: {key}={masked}")
                else:
                    print(f"{i:2d}: {line}")
            else:
                print(f"{i:2d}: {line}")
        else:
            print(f"{i:2d}: {line}")
    
    print("-" * 60)
    
except Exception as e:
    print(f"错误: {e}")
    import traceback
    traceback.print_exc()
