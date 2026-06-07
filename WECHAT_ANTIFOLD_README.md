# 微信朋友圈防折叠工具

一个简单实用的 Python 工具，帮助你的微信朋友圈文本避免被折叠。

## 📖 背景

微信朋友圈在显示长文本时会自动折叠，超过约6行的内容会被收起，需要点击"全文"才能查看。这个工具通过在文本中智能插入不可见字符，让你的文本完整展示，无需点击"全文"。

## ✨ 特性

- **4种处理方法**：零宽字符、不可见字符、混合模式、智能空格
- **可调节密度**：控制不可见字符的插入频率
- **智能分段**：自动优化文本段落结构
- **批量处理**：支持同时处理多条文本
- **预览功能**：可视化显示插入的不可见字符
- **纯Python实现**：无需额外依赖，开箱即用

## 🚀 快速开始

### 方法1: 命令行演示模式

```bash
# 运行演示程序，查看各种方法的效果
python wechat_moments_antifold.py
```

### 方法2: 交互模式

```bash
# 启动交互式界面，输入你的文本进行处理
python wechat_moments_antifold.py --interactive
```

### 方法3: 在代码中使用

```python
from wechat_moments_antifold import WeChatMomentsAntiFold

# 创建工具实例
tool = WeChatMomentsAntiFold()

# 处理文本
text = "你的朋友圈文本内容..."
result = tool.process(text, method='zero_width', density=3)

# 复制result到微信朋友圈即可
print(result)
```

## 📚 使用方法详解

### 基本处理

```python
from wechat_moments_antifold import WeChatMomentsAntiFold

tool = WeChatMomentsAntiFold()

# 原始文本
text = """
今天天气真不错，阳光明媚，心情也跟着好起来了。
早上去公园跑步，看到很多人在锻炼身体。
下午打算去咖啡馆看书，享受悠闲的周末时光。
"""

# 处理文本（推荐使用零宽字符法）
result = tool.process(text, method='zero_width', density=3)
```

### 处理方法说明

| 方法 | 说明 | 推荐度 | 适用场景 |
|------|------|--------|---------|
| `zero_width` | 零宽字符法 | ⭐⭐⭐⭐⭐ | 通用，兼容性最好 |
| `invisible` | 不可见字符法 | ⭐⭐⭐⭐ | 备选方案 |
| `mixed` | 混合字符法 | ⭐⭐⭐⭐ | 需要更强效果时 |
| `smart_space` | 智能空格法 | ⭐⭐⭐ | 中英文混排文本 |

### 密度参数说明

- `density=1`: 每个字符后都插入（密度最大，最不容易折叠）
- `density=3`: 每3个字符插入一次（推荐，效果好且不影响性能）
- `density=5`: 每5个字符插入一次（较为保守）
- `density=10`: 每10个字符插入一次（最保守）

### 智能分段

```python
# 对长文本进行智能分段
text = "很长的一段文本..."
paragraphed = tool.add_paragraph_breaks(text, max_length=80)

# 再进行防折叠处理
result = tool.process(paragraphed, method='zero_width', density=3)
```

### 批量处理

```python
texts = [
    "文本1...",
    "文本2...",
    "文本3...",
]

results = [tool.process(t, method='zero_width', density=3) for t in texts]
```

### 调试和预览

```python
# 预览不可见字符（调试用）
processed = tool.process(text)
preview = tool.preview_invisible_chars(processed)
print(preview)  # 会显示 [U+200B] 等标记

# 统计不可见字符
counts = tool.count_invisible_chars(processed)
print(counts)  # {'零宽空格': 15, '零宽非连接符': 12}
```

## 📋 完整示例

查看 `wechat_antifold_example.py` 文件，里面包含了6个实用示例：

1. **基本使用** - 最简单的用法
2. **处理长文本** - 包含智能分段
3. **比较不同方法** - 看看各方法的区别
4. **实际应用场景** - 产品推广文案示例
5. **API调用方式** - 批量处理
6. **高级功能** - 预览和调试

运行示例：

```bash
python wechat_antifold_example.py
```

## 🎯 实际应用场景

### 场景1: 个人分享

```python
text = """
今天去了一家新开的咖啡馆，环境超级棒！
☕ 拿铁的拉花很精致
🍰 提拉米苏入口即化
📚 还有很多书可以看
强烈推荐给喜欢安静的朋友们～
"""

result = tool.process(text, method='zero_width', density=3)
```

### 场景2: 产品推广

```python
text = """
🌟 新品上市，限时优惠 🌟

✨ 产品特点：
• 天然成分，安全放心
• 效果显著，好评如潮
• 性价比超高

🎁 优惠活动：
前100名享受8折优惠

📞 咨询请私信～
"""

# 推广文案建议使用较高密度
result = tool.process(text, method='zero_width', density=2)
```

### 场景3: 活动通知

```python
text = """
📢【重要通知】📢

各位小伙伴注意啦！

下周六（11月15日）我们将举办年度聚会：
🕐 时间：下午2点
📍 地点：市中心咖啡馆
🎉 活动：游戏、抽奖、晚餐

请大家提前报名，名额有限！
"""

result = tool.process(text, method='zero_width', density=3)
```

## 🔧 技术原理

### 零宽字符

零宽字符是Unicode字符集中的特殊字符，它们在文本中不可见，但会被系统识别为字符。常用的零宽字符包括：

- `U+200B` - 零宽空格 (Zero Width Space)
- `U+200C` - 零宽非连接符 (Zero Width Non-Joiner)
- `U+200D` - 零宽连接符 (Zero Width Joiner)
- `U+FEFF` - 零宽非断空格 (Zero Width No-Break Space)

### 工作原理

微信朋友圈的折叠机制是基于文本的行数和字符数来判断的。通过在文本中插入零宽字符：

1. **改变文本特征**：插入的字符改变了文本的数字指纹
2. **不影响显示**：零宽字符不可见，不影响阅读体验
3. **绕过检测**：让折叠算法认为这是"特殊"文本

### 为什么有效？

- 微信的折叠算法可能对"纯文本"和"特殊文本"有不同的处理策略
- 包含特殊Unicode字符的文本可能被归类为"富文本"或"特殊格式文本"
- 零宽字符的存在改变了文本的哈希值和特征码

## ⚠️ 注意事项

1. **适度使用**：过度使用可能被平台检测
2. **密度控制**：建议density设置为3-5，既有效又不过分
3. **内容质量**：工具只是辅助，内容质量才是关键
4. **规则变化**：微信可能会更新算法，工具效果可能随时间变化
5. **合规使用**：请遵守微信平台的使用规范，不要用于违规内容

## 📊 效果对比

| 处理前 | 处理后 |
|--------|--------|
| 超过6行会被折叠 | 完整显示，无需展开 |
| 需要点击"全文" | 直接阅读 |
| 阅读体验差 | 阅读体验好 |
| 互动率低 | 互动率提高 |

## 🤔 常见问题

### Q1: 为什么有时候还是会被折叠？

A: 可能的原因：
- 密度设置过低，尝试调低density参数（如从5改为3）
- 文本过长，建议配合智能分段使用
- 微信算法更新，可以尝试其他method

### Q2: 会影响文本的复制粘贴吗？

A: 不会。零宽字符会随着文本一起被复制，不影响正常使用。

### Q3: 所有手机都有效吗？

A: 大部分情况下有效。不同手机和微信版本可能略有差异，建议先小范围测试。

### Q4: 会被封号吗？

A: 正常使用不会。这只是利用Unicode字符的特性，不是攻击或作弊行为。但请勿用于发布违规内容。

### Q5: 可以用于其他平台吗？

A: 理论上可以，但效果因平台而异。建议针对不同平台单独测试。

## 🛠️ 开发和贡献

### 项目结构

```
.
├── wechat_moments_antifold.py     # 核心工具类
├── wechat_antifold_example.py     # 使用示例
├── WECHAT_ANTIFOLD_README.md      # 本文档
└── requirements.txt                # 项目依赖（本工具无需额外依赖）
```

### 运行测试

```bash
# 运行演示程序
python wechat_moments_antifold.py

# 运行所有示例
python wechat_antifold_example.py
```

## 📝 更新日志

### v1.0.0 (2025-11-07)

- ✨ 初始版本发布
- 🎯 支持4种处理方法
- 📊 可调节插入密度
- 🔧 智能分段功能
- 🐛 预览和调试功能
- 📚 完整示例和文档

## 📄 许可证

本项目仅供学习和研究使用。使用本工具产生的任何后果由使用者自行承担。

## 🙏 致谢

感谢所有为Unicode标准做出贡献的开发者们！

---

**祝使用愉快！** 🎉

如有问题或建议，欢迎反馈！

