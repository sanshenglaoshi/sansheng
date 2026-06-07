#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
微信朋友圈防折叠工具 - 简单使用示例
"""

from wechat_moments_antifold import WeChatMomentsAntiFold


def example_1_basic():
    """示例1: 基本使用"""
    print("=" * 60)
    print("示例1: 基本使用")
    print("=" * 60)
    
    tool = WeChatMomentsAntiFold()
    
    text = "这是一段很长的文本，需要在微信朋友圈发布。通常超过6行就会被折叠，但使用我们的工具处理后，就可以避免被折叠了。"
    
    # 使用零宽字符法处理
    result = tool.process(text, method='zero_width', density=3)
    
    print(f"原文: {text}")
    print(f"\n处理后: {result}")
    print(f"\n提示: 肉眼看不出区别，但已插入不可见字符！")


def example_2_long_text():
    """示例2: 处理长文本"""
    print("\n" + "=" * 60)
    print("示例2: 处理长文本")
    print("=" * 60)
    
    tool = WeChatMomentsAntiFold()
    
    long_text = """
人生就像一场旅行，不必在乎目的地，在乎的是沿途的风景以及看风景的心情。

今天在咖啡馆遇到一个有趣的人，我们聊了很多关于梦想和现实的话题。他说，很多人都在为生活奔波，却忘记了生活本身的意义。

这句话让我想了很久。是啊，我们每天忙忙碌碌，追逐着所谓的成功，但真正的幸福是什么呢？或许就是那些简单的时刻：一杯咖啡的香气，一本好书的陪伴，一次真诚的对话。

希望我们都能在繁忙中找到属于自己的那份宁静。
    """.strip()
    
    # 先智能分段
    paragraphed = tool.add_paragraph_breaks(long_text, max_length=80)
    
    # 再处理防折叠
    result = tool.process(paragraphed, method='zero_width', density=3)
    
    print("处理后的文本:")
    print("-" * 60)
    print(result)
    print("-" * 60)
    
    # 显示统计
    counts = tool.count_invisible_chars(result)
    print(f"\n插入了 {sum(counts.values())} 个不可见字符")


def example_3_compare_methods():
    """示例3: 比较不同方法"""
    print("\n" + "=" * 60)
    print("示例3: 比较不同方法的效果")
    print("=" * 60)
    
    tool = WeChatMomentsAntiFold()
    
    text = "这是一个测试文本，用来比较不同处理方法的效果。"
    
    methods = [
        ('zero_width', '零宽字符法'),
        ('invisible', '不可见字符法'),
        ('mixed', '混合字符法'),
        ('smart_space', '智能空格法'),
    ]
    
    for method_key, method_name in methods:
        result = tool.process(text, method=method_key, density=3)
        counts = tool.count_invisible_chars(result)
        total_invisible = sum(counts.values())
        
        print(f"\n{method_name}:")
        print(f"  插入字符数: {total_invisible}")
        print(f"  处理后长度: {len(result)}")


def example_4_practical():
    """示例4: 实际应用场景"""
    print("\n" + "=" * 60)
    print("示例4: 实际应用场景 - 产品推广文案")
    print("=" * 60)
    
    tool = WeChatMomentsAntiFold()
    
    # 模拟一个产品推广文案
    marketing_text = """
🌟【新品上市】限时优惠🌟

亲爱的朋友们，我们的新产品终于上市啦！

✨产品特点：
• 100%天然原料，安全放心
• 经过多次测试，效果显著
• 性价比超高，物超所值

🎁限时优惠：
前100名购买的客户可享受8折优惠，还有精美礼品赠送！

💝适合人群：
所有追求品质生活的朋友们

📞咨询方式：
私信我或评论区留言，我会第一时间回复大家！

感谢大家一直以来的支持与信任！❤️
    """.strip()
    
    # 处理文案
    result = tool.process(marketing_text, method='zero_width', density=4)
    
    print("处理后的推广文案:")
    print("-" * 60)
    print(result)
    print("-" * 60)
    
    print("\n✅ 这样的文案在朋友圈发布时不会被折叠，展示效果更好！")


def example_5_api_usage():
    """示例5: API调用方式"""
    print("\n" + "=" * 60)
    print("示例5: 作为API使用")
    print("=" * 60)
    
    tool = WeChatMomentsAntiFold()
    
    # 场景：批量处理多条文本
    texts = [
        "今天天气真好，心情也跟着好起来了！",
        "分享一个好消息，我们的项目成功上线了！",
        "生活不止眼前的苟且，还有诗和远方。",
    ]
    
    print("批量处理结果：\n")
    for i, text in enumerate(texts, 1):
        result = tool.process(text, method='zero_width', density=3)
        print(f"{i}. 原文: {text}")
        print(f"   处理: {result}")
        print()


def example_6_advanced():
    """示例6: 高级功能"""
    print("\n" + "=" * 60)
    print("示例6: 高级功能 - 预览和调试")
    print("=" * 60)
    
    tool = WeChatMomentsAntiFold()
    
    text = "这是一个简短的测试"
    result = tool.process(text, method='zero_width', density=2)
    
    print(f"原文: {text}")
    print(f"处理后: {result}")
    print(f"\n预览不可见字符:")
    print(tool.preview_invisible_chars(result))
    
    print(f"\n详细统计:")
    counts = tool.count_invisible_chars(result)
    for char_name, count in counts.items():
        print(f"  {char_name}: {count}个")


if __name__ == '__main__':
    # 运行所有示例
    example_1_basic()
    example_2_long_text()
    example_3_compare_methods()
    example_4_practical()
    example_5_api_usage()
    example_6_advanced()
    
    print("\n\n" + "=" * 60)
    print("✨ 所有示例运行完毕！")
    print("=" * 60)
    print("\n使用建议：")
    print("1. 推荐使用 'zero_width' 方法，兼容性最好")
    print("2. density 设置为 3-5 效果较好")
    print("3. 长文本建议先使用智能分段功能")
    print("4. 处理后的文本直接复制到微信即可")
    print("\n祝使用愉快！🎉")

