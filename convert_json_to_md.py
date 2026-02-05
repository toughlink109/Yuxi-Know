#!/usr/bin/env python3
"""
JSON 到 Markdown 转换工具

用于处理从 Deep Agent 界面复制的 JSON 格式输出，提取其中的 content 字段并转换为正确的 Markdown 格式。

使用方法：
1. 将从界面复制的 JSON 输出粘贴到 input.json 文件中
2. 运行脚本：python convert_json_to_md.py
3. 转换后的内容将保存为 final_report.md 文件
"""

import json
import os


def convert_json_to_md(input_file="input.json", output_file="final_report.md"):
    """
    从 JSON 文件中提取 content 字段并转换为 Markdown 文件
    
    Args:
        input_file: 包含 JSON 输出的输入文件路径
        output_file: 转换后的 Markdown 文件路径
    """
    try:
        # 读取输入文件
        with open(input_file, 'r', encoding='utf-8') as f:
            input_content = f.read().strip()
        
        # 解析 JSON
        data = json.loads(input_content)
        
        # 提取 content 字段
        if 'content' in data:
            md_content = data['content']
        else:
            print("错误：输入 JSON 中没有 'content' 字段")
            return False
        
        # 处理转义字符（确保换行符正确显示）
        md_content = md_content.replace('\\n', '\n')
        
        # 保存为 Markdown 文件
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(md_content)
        
        print(f"✓ 转换成功！")
        print(f"✓ 输入文件: {input_file}")
        print(f"✓ 输出文件: {output_file}")
        print(f"✓ 转换内容长度: {len(md_content)} 字符")
        return True
        
    except json.JSONDecodeError as e:
        print(f"错误：JSON 解析失败 - {e}")
        print("请确保 input.json 文件包含有效的 JSON 格式内容")
        return False
    except FileNotFoundError:
        print(f"错误：输入文件 '{input_file}' 不存在")
        print("请将从界面复制的 JSON 输出粘贴到 input.json 文件中")
        return False
    except Exception as e:
        print(f"错误：{e}")
        return False


def main():
    """主函数"""
    print("====================================")
    print("JSON 到 Markdown 转换工具")
    print("====================================")
    
    # 检查输入文件是否存在
    if not os.path.exists("input.json"):
        # 创建示例 input.json 文件
        sample_input = '''{
  "content": "# 示例报告\n\n## 引言\n\n这是一个示例报告。\n\n## 结论\n\n报告结束。"
}
'''
        with open("input.json", 'w', encoding='utf-8') as f:
            f.write(sample_input)
        print("已创建示例 input.json 文件，请将从界面复制的 JSON 输出粘贴到该文件中")
        return
    
    # 执行转换
    success = convert_json_to_md()
    
    if success:
        print("\n✓ 转换完成！您现在可以打开 final_report.md 文件查看转换后的内容。")
    else:
        print("\n✗ 转换失败，请检查错误信息并重试。")


if __name__ == "__main__":
    main()
