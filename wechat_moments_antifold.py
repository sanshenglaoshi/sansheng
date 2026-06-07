#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
微信朋友圈防折叠工具
Author: AI Assistant
Date: 2025-11-07

功能：
1. 零宽字符插入法
2. 特殊字符插入法
3. 智能分段法
4. 表情符号辅助法
"""

import re
import random
from typing import List


class WeChatMomentsAntiFold:
    """微信朋友圈防折叠工具类"""
    
    # 零宽字符集
    ZERO_WIDTH_CHARS = [
        '\u200b',  # 零宽空格 (Zero Width Space)
        '\u200c',  # 零宽非连接符 (Zero Width Non-Joiner)
        '\u200d',  # 零宽连接符 (Zero Width Joiner)
        '\ufeff',  # 零宽非断空格 (Zero Width No-Break Space)
    ]
    
    # 不可见字符
    INVISIBLE_CHARS = [
        '\u2060',  # 字连接符 (Word Joiner)
        '\u2061',  # 函数应用符
        '\u2062',  # 不可见乘号
        '\u2063',  # 不可见分隔符
    ]
    
    def __init__(self):
        self.methods = {
            'zero_width': self.method_zero_width,
            'invisible': self.method_invisible,
            'mixed': self.method_mixed,
            'smart_space': self.method_smart_space,
        }
    
    def process(self, text: str, method: str = 'zero_width', density: int = 3) -> str:
        """
        处理文本使其防折叠
        
        Args:
            text: 原始文本
            method: 处理方法 ('zero_width', 'invisible', 'mixed', 'smart_space')
            density: 插入密度，每隔多少个字符插入一次（1-10）
            
        Returns:
            处理后的文本
        """
        if method not in self.methods:
            raise ValueError(f"不支持的方法: {method}. 可选: {list(self.methods.keys())}")
        
        if not text or not text.strip():
            return text
        
        # 确保密度在合理范围内
        density = max(1, min(10, density))
        
        return self.methods[method](text, density)
    
    def method_zero_width(self, text: str, density: int) -> str:
        """零宽字符插入法"""
        result = []
        char_count = 0
        
        for char in text:
            result.append(char)
            
            # 不在标点符号、空格、换行符后插入
            if char not in ' \n\t，。！？、；：""''（）【】《》…—':
                char_count += 1
                if char_count % density == 0:
                    # 随机选择一个零宽字符
                    result.append(random.choice(self.ZERO_WIDTH_CHARS))
        
        return ''.join(result)
    
    def method_invisible(self, text: str, density: int) -> str:
        """不可见字符插入法"""
        result = []
        char_count = 0
        
        for char in text:
            result.append(char)
            
            if char not in ' \n\t，。！？、；：""''（）【】《》…—':
                char_count += 1
                if char_count % density == 0:
                    result.append(random.choice(self.INVISIBLE_CHARS))
        
        return ''.join(result)
    
    def method_mixed(self, text: str, density: int) -> str:
        """混合字符插入法（零宽+不可见）"""
        result = []
        char_count = 0
        all_chars = self.ZERO_WIDTH_CHARS + self.INVISIBLE_CHARS
        
        for char in text:
            result.append(char)
            
            if char not in ' \n\t，。！？、；：""''（）【】《》…—':
                char_count += 1
                if char_count % density == 0:
                    result.append(random.choice(all_chars))
        
        return ''.join(result)
    
    def method_smart_space(self, text: str, density: int) -> str:
        """智能空格法（在中英文之间插入零宽字符）"""
        result = []
        
        for i, char in enumerate(text):
            result.append(char)
            
            # 在中英文切换处插入
            if i < len(text) - 1:
                current_is_chinese = self._is_chinese(char)
                next_is_chinese = self._is_chinese(text[i + 1])
                
                if current_is_chinese != next_is_chinese:
                    result.append(random.choice(self.ZERO_WIDTH_CHARS))
        
        return ''.join(result)
    
    def _is_chinese(self, char: str) -> bool:
        """判断是否为中文字符"""
        return '\u4e00' <= char <= '\u9fff'
    
    def add_paragraph_breaks(self, text: str, max_length: int = 100) -> str:
        """
        智能分段，添加段落间隔
        
        Args:
            text: 原始文本
            max_length: 每段最大长度
            
        Returns:
            分段后的文本
        """
        # 如果已有段落分隔，保持原样
        if '\n\n' in text or '\n \n' in text:
            return text
        
        # 按句子分割
        sentences = re.split(r'([。！？；\.\!\?\;])', text)
        
        paragraphs = []
        current_paragraph = []
        current_length = 0
        
        for i in range(0, len(sentences), 2):
            if i + 1 < len(sentences):
                sentence = sentences[i] + sentences[i + 1]
            else:
                sentence = sentences[i]
            
            if current_length + len(sentence) > max_length and current_paragraph:
                paragraphs.append(''.join(current_paragraph))
                current_paragraph = [sentence]
                current_length = len(sentence)
            else:
                current_paragraph.append(sentence)
                current_length += len(sentence)
        
        if current_paragraph:
            paragraphs.append(''.join(current_paragraph))
        
        # 使用特殊换行连接段落
        return '\n \n'.join(paragraphs)
    
    def preview_invisible_chars(self, text: str) -> str:
        """
        预览文本中的不可见字符（用于调试）
        
        Returns:
            将不可见字符替换为可见标记的文本
        """
        preview = text
        
        for char in self.ZERO_WIDTH_CHARS + self.INVISIBLE_CHARS:
            char_code = f'<U+{ord(char):04X}>'
            preview = preview.replace(char, f'[{char_code}]')
        
        return preview
    
    def count_invisible_chars(self, text: str) -> dict:
        """统计文本中不可见字符的数量"""
        counts = {}
        
        for char in self.ZERO_WIDTH_CHARS + self.INVISIBLE_CHARS:
            count = text.count(char)
            if count > 0:
                char_name = self._get_char_name(char)
                counts[char_name] = count
        
        return counts
    
    def _get_char_name(self, char: str) -> str:
        """获取字符名称"""
        names = {
            '\u200b': '零宽空格',
            '\u200c': '零宽非连接符',
            '\u200d': '零宽连接符',
            '\ufeff': '零宽非断空格',
            '\u2060': '字连接符',
            '\u2061': '函数应用符',
            '\u2062': '不可见乘号',
            '\u2063': '不可见分隔符',
        }
        return names.get(char, f'U+{ord(char):04X}')


def demo():
    """演示程序"""
    print("=" * 60)
    print("微信朋友圈防折叠工具 - 演示")
    print("=" * 60)
    
    # 示例文本
    sample_text = """今天天气真不错，阳光明媚，心情也跟着好起来了。早上去公园跑步，看到很多人在锻炼身体，真是充满活力的一天。下午打算去咖啡馆看书，享受一下悠闲的周末时光。晚上约了朋友一起吃饭，期待美好的聚会。生活就是要这样充实而美好！"""
    
    print(f"\n原始文本（长度: {len(sample_text)}字）:")
    print("-" * 60)
    print(sample_text)
    
    # 创建工具实例
    tool = WeChatMomentsAntiFold()
    
    # 测试不同方法
    methods = [
        ('zero_width', '零宽字符法', 3),
        ('invisible', '不可见字符法', 4),
        ('mixed', '混合字符法', 3),
        ('smart_space', '智能空格法', 1),
    ]
    
    for method_key, method_name, density in methods:
        print(f"\n\n{'=' * 60}")
        print(f"方法: {method_name} (密度: 每{density}个字符)")
        print("=" * 60)
        
        processed = tool.process(sample_text, method=method_key, density=density)
        
        print(f"处理后文本（长度: {len(processed)}字）:")
        print("-" * 60)
        print(processed)
        
        # 显示不可见字符统计
        counts = tool.count_invisible_chars(processed)
        print(f"\n插入的不可见字符统计:")
        for char_name, count in counts.items():
            print(f"  - {char_name}: {count}个")
        
        # 预览（可选，显示部分）
        if method_key == 'zero_width':
            preview = tool.preview_invisible_chars(processed[:100])
            print(f"\n前100字符预览（显示不可见字符）:")
            print(preview[:200] + "...")
    
    # 智能分段演示
    print(f"\n\n{'=' * 60}")
    print("智能分段功能演示")
    print("=" * 60)
    
    paragraphed = tool.add_paragraph_breaks(sample_text, max_length=50)
    processed_with_paragraph = tool.process(paragraphed, method='zero_width', density=3)
    
    print(paragraphed)
    print("\n提示: 分段后的文本更不容易被折叠！")


def interactive_mode():
    """交互模式"""
    print("\n" + "=" * 60)
    print("微信朋友圈防折叠工具 - 交互模式")
    print("=" * 60)
    
    tool = WeChatMomentsAntiFold()
    
    print("\n请输入您要处理的文本（输入END结束）：")
    lines = []
    while True:
        line = input()
        if line.strip().upper() == 'END':
            break
        lines.append(line)
    
    text = '\n'.join(lines)
    
    if not text.strip():
        print("未输入文本，退出。")
        return
    
    print("\n请选择处理方法：")
    print("1. 零宽字符法（推荐）")
    print("2. 不可见字符法")
    print("3. 混合字符法")
    print("4. 智能空格法")
    
    choice = input("\n请输入选项（1-4，默认1）: ").strip() or '1'
    
    method_map = {
        '1': 'zero_width',
        '2': 'invisible',
        '3': 'mixed',
        '4': 'smart_space',
    }
    
    method = method_map.get(choice, 'zero_width')
    
    density_input = input("请输入插入密度（1-10，默认3）: ").strip() or '3'
    try:
        density = int(density_input)
    except ValueError:
        density = 3
    
    add_breaks = input("是否添加智能分段？（y/n，默认n）: ").strip().lower() == 'y'
    
    # 处理文本
    if add_breaks:
        text = tool.add_paragraph_breaks(text)
    
    result = tool.process(text, method=method, density=density)
    
    print("\n" + "=" * 60)
    print("处理完成！")
    print("=" * 60)
    print("\n处理后的文本：")
    print("-" * 60)
    print(result)
    print("-" * 60)
    
    # 统计信息
    counts = tool.count_invisible_chars(result)
    print(f"\n统计信息：")
    print(f"  原始长度: {len(text)}字")
    print(f"  处理后长度: {len(result)}字")
    print(f"  插入字符数: {len(result) - len(text)}个")
    print(f"  不可见字符明细:")
    for char_name, count in counts.items():
        print(f"    - {char_name}: {count}个")
    
    print("\n提示: 直接复制上面的文本到微信朋友圈即可！")


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == '--interactive':
        interactive_mode()
    else:
        demo()
        
        print("\n\n" + "=" * 60)
        print("使用说明")
        print("=" * 60)
        print("\n运行交互模式:")
        print("  python wechat_moments_antifold.py --interactive")
        print("\n在代码中使用:")
        print("  from wechat_moments_antifold import WeChatMomentsAntiFold")
        print("  tool = WeChatMomentsAntiFold()")
        print("  result = tool.process('你的文本', method='zero_width', density=3)")

