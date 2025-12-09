#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""读取并显示 .env 文件内容"""
import os
from pathlib import Path

def main():
    env_path = Path(".env")
    
    print("=" * 60)
    print("读取 .env 文件")
    print("=" * 60)
    print()
    
    if not env_path.exists():
        print("✗ .env 文件不存在")
        print("\n提示: 请从 .env.example 复制并创建 .env 文件")
        print("命令: copy .env.example .env")
        return
    
    # 读取文件
    try:
        content = env_path.read_text(encoding='utf-8')
        lines = [line.rstrip() for line in content.strip().split('\n')]
        
        print(f"✓ 文件路径: {env_path.absolute()}")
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
        
        # 检查 API Key
        api_key = None
        for line in lines:
            if line.strip().startswith('OPENAI_API_KEY='):
                api_key = line.split('=', 1)[1].strip()
                break
        
        if api_key:
            if api_key != 'your_api_key_here' and api_key:
                print("✓ API Key 已设置")
                print(f"  (已隐藏敏感信息)")
            else:
                print("⚠ API Key 未设置或仍为默认值")
        else:
            print("⚠ 未找到 OPENAI_API_KEY 配置")
        
    except Exception as e:
        print(f"✗ 读取文件时出错: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
