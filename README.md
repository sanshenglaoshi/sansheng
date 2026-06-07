# 🕷️ AJAX 爬虫完整教程

这是一个专门针对 AJAX 请求的爬虫学习项目，包含理论和实战代码。

## 📚 什么是 AJAX 请求？

AJAX (Asynchronous JavaScript And XML) 是一种在不重新加载整个页面的情况下，与服务器交换数据并更新部分网页的技术。

**特点：**
- 页面不刷新，数据动态加载
- 数据通常是 JSON 格式
- 在浏览器开发者工具的 Network > XHR/Fetch 中可见

## 🎯 为什么要学习爬取 AJAX？

现代网站大多使用 AJAX 技术：
- 电商网站的商品列表
- 社交媒体的动态加载
- 视频网站的评论区
- 新闻网站的无限滚动

**传统爬虫问题：**
```python
# 传统方式爬取网页
response = requests.get("https://example.com")
soup = BeautifulSoup(response.text, 'html.parser')
# ❌ 找不到数据！因为数据是通过 AJAX 动态加载的
```

**正确方式：**
```python
# 直接请求 AJAX 接口
response = requests.get("https://example.com/api/data")
data = response.json()
# ✅ 直接获取 JSON 数据！
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 学习教程

运行教程文件，学习三种处理 AJAX 的方法：

```bash
python ajax_crawler_tutorial.py
```

### 3. 实战练习

使用练习文件，爬取你自己的目标网站：

```bash
python ajax_practice.py
```

## 📖 文件说明

### 📄 ajax_crawler_tutorial.py
**完整的 AJAX 爬虫教程**，包含：
- ✅ 方法 1: 直接请求 AJAX 接口（推荐）
- ✅ 方法 2: 使用爬虫类处理复杂请求
- ✅ 方法 3: 使用 Selenium 处理动态网页
- ✅ 实战技巧和最佳实践
- ✅ 真实案例演示

### 📄 ajax_practice.py
**实战练习文件**，特点：
- 🎯 模板化设计，填空即用
- 🔍 内置调试助手
- 💾 自动保存数据
- ⚠️ 完善的错误处理

### 📄 requirements.txt
项目依赖列表

## 🔍 如何找到 AJAX 请求？

### 步骤详解：

#### 1️⃣ 打开开发者工具
- 按 `F12` 或右键 → 检查

#### 2️⃣ 切换到 Network（网络）标签
- 勾选 "Preserve log"（保留日志）
- 清空现有请求（垃圾桶图标）

#### 3️⃣ 筛选 XHR 或 Fetch
- 点击 "XHR" 或 "Fetch" 按钮

#### 4️⃣ 操作网页触发请求
- 滚动页面
- 点击"加载更多"
- 切换分页
- 观察 Network 标签中出现的新请求

#### 5️⃣ 分析请求
点击请求，查看：
- **Headers（请求头）**
  - Request URL: `https://api.example.com/data`
  - Request Method: `GET` 或 `POST`
  - User-Agent: 浏览器标识
  - Referer: 来源页面
  - Cookie: 可能需要

- **Payload（请求数据）**
  - Query String Parameters（URL 参数）
  - Form Data（表单数据）

- **Preview/Response（响应）**
  - 查看返回的数据结构
  - 确认这是你要的数据

#### 6️⃣ 复制请求信息
- 右键请求 → Copy → Copy as cURL
- 使用在线工具转换为 Python 代码
- 或手动填写到 `ajax_practice.py`

## 💡 实战示例

### 示例 1：爬取分页数据

```python
import requests

# AJAX 接口地址
url = "https://example.com/api/products"

# 爬取前 5 页
for page in range(1, 6):
    params = {
        'page': page,
        'size': 20
    }
    
    headers = {
        'User-Agent': 'Mozilla/5.0...',
        'Referer': 'https://example.com'
    }
    
    response = requests.get(url, params=params, headers=headers)
    data = response.json()
    
    print(f"第 {page} 页: {len(data['items'])} 条数据")
    
    # 处理数据
    for item in data['items']:
        print(f"- {item['title']}: {item['price']}")
```

### 示例 2：POST 请求

```python
import requests

url = "https://example.com/api/search"

data = {
    'keyword': 'python',
    'sort': 'price',
    'order': 'desc'
}

headers = {
    'Content-Type': 'application/json',
    'User-Agent': 'Mozilla/5.0...'
}

response = requests.post(url, json=data, headers=headers)
result = response.json()

print(f"找到 {result['total']} 个结果")
```

### 示例 3：带 Cookie 的请求

```python
import requests

url = "https://example.com/api/user/favorites"

headers = {
    'User-Agent': 'Mozilla/5.0...',
    'Cookie': 'session_id=abc123; user_id=456'
}

response = requests.get(url, headers=headers)
favorites = response.json()

print(f"收藏了 {len(favorites)} 个商品")
```

## 🛠️ 常见问题解决

### ❓ 问题 1: 返回 403 Forbidden

**原因：** 缺少必要的请求头

**解决：**
```python
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Referer': 'https://example.com',  # 添加来源页面
    'Accept': 'application/json'
}
```

### ❓ 问题 2: 返回空数据或错误数据

**原因：** 参数不正确

**解决：**
- 仔细检查开发者工具中的参数
- 注意参数的数据类型（字符串/数字）
- 确认参数名称完全一致（区分大小写）

### ❓ 问题 3: 返回 401 Unauthorized

**原因：** 需要登录或认证

**解决：**
```python
# 方法 1: 添加 Cookie
headers = {
    'Cookie': '从开发者工具复制完整的 Cookie'
}

# 方法 2: 使用 Session
session = requests.Session()
session.get('https://example.com/login')  # 先访问登录页
# 然后用 session 发送后续请求
```

### ❓ 问题 4: 数据是加密的

**原因：** 网站对数据进行了加密或签名

**解决：**
- 使用 Selenium 让浏览器自动解密
- 分析加密算法（难度较大）
- 寻找其他数据源

### ❓ 问题 5: 请求过快被封 IP

**原因：** 触发了反爬虫机制

**解决：**
```python
import time
import random

for page in range(1, 100):
    # 请求数据
    data = fetch_data(page)
    
    # 随机延迟 1-3 秒
    time.sleep(random.uniform(1, 3))
```

## 📊 对比：三种方法的优劣

| 方法 | 优点 | 缺点 | 适用场景 |
|------|------|------|----------|
| **直接请求 API** | ✅ 速度快<br>✅ 效率高<br>✅ 资源占用少 | ❌ 需要分析接口<br>❌ 可能有反爬 | 大部分 AJAX 网站 |
| **Selenium** | ✅ 万能<br>✅ 所见即所得<br>✅ 自动处理 JS | ❌ 速度慢<br>❌ 资源占用大 | 复杂的动态网站 |
| **Playwright/Puppeteer** | ✅ 比 Selenium 快<br>✅ 功能强大 | ❌ 学习成本高 | 需要自动化操作 |

## 🎯 学习路线

### 第 1 天：理论学习
- ✅ 了解 AJAX 原理
- ✅ 学习使用开发者工具
- ✅ 运行 `ajax_crawler_tutorial.py`

### 第 2 天：简单实战
- ✅ 找一个简单的 AJAX 网站
- ✅ 使用 `ajax_practice.py` 爬取
- ✅ 成功获取数据并保存

### 第 3 天：进阶练习
- ✅ 处理分页数据
- ✅ 处理 POST 请求
- ✅ 添加错误处理和重试

### 第 4 天：复杂场景
- ✅ 需要 Cookie 的请求
- ✅ 需要登录的网站
- ✅ 学习 Selenium

### 第 5 天：项目实战
- ✅ 选择一个实际项目
- ✅ 完整的数据采集流程
- ✅ 数据清洗和存储

## 🔗 推荐资源

### 在线工具
- [cURL to Python Converter](https://curlconverter.com/) - 将 cURL 命令转换为 Python
- [JSON Formatter](https://jsonformatter.org/) - 格式化 JSON 数据
- [Postman](https://www.postman.com/) - API 测试工具

### 学习资料
- [Requests 官方文档](https://requests.readthedocs.io/)
- [Selenium 中文文档](https://selenium-python-zh.readthedocs.io/)
- [MDN Web 文档 - AJAX](https://developer.mozilla.org/zh-CN/docs/Web/Guide/AJAX)

## ⚠️ 法律和道德

**重要提示：**
1. ✅ 遵守网站的 `robots.txt` 协议
2. ✅ 尊重网站的服务条款
3. ✅ 不要频繁请求造成服务器压力
4. ✅ 个人学习研究可以，商业用途需授权
5. ✅ 不要爬取个人隐私数据
6. ✅ 添加合理的延迟（建议 1-2 秒）

**友好爬虫示例：**
```python
import time
import random

headers = {
    'User-Agent': 'MyBot/1.0 (Learning Purpose; contact@example.com)'
}

for i in range(100):
    response = requests.get(url, headers=headers)
    time.sleep(random.uniform(2, 5))  # 2-5秒随机延迟
```

## 💬 需要帮助？

如果遇到问题：
1. 检查本 README 的常见问题部分
2. 阅读代码中的详细注释
3. 运行调试助手检查配置
4. 把具体的错误信息和目标网站告诉我

## 📝 练习任务

完成以下练习，巩固学习：

- [ ] 任务 1: 爬取 GitHub API 的仓库搜索结果
- [ ] 任务 2: 爬取一个新闻网站的文章列表（AJAX 加载）
- [ ] 任务 3: 爬取电商网站的商品列表（处理分页）
- [ ] 任务 4: 爬取需要 Cookie 的个人收藏数据
- [ ] 任务 5: 使用 Selenium 爬取复杂的动态网站

## 🎉 总结

**AJAX 爬虫的核心思路：**
1. 🔍 找到真正的数据接口（而不是页面 URL）
2. 📋 分析请求参数和请求头
3. 🚀 直接请求 API 获取数据
4. 💾 处理和保存数据

**记住：** 直接请求 API 比渲染整个网页快 10-100 倍！

---

**开始你的 AJAX 爬虫之旅吧！** 🚀

如果这个教程对你有帮助，别忘了给个 Star ⭐


