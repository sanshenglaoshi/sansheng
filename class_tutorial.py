"""
Python 类（Class）完整教程
从零开始学习面向对象编程
"""


# ============================================
# 第一部分：类的基础概念
# ============================================

print("=" * 60)
print("第一部分：什么是类？")
print("=" * 60)

"""
类（Class）就像一个"模板"或"图纸"
对象（Object）就是根据这个模板创建出来的"实例"

类比：
- 类 = 汽车设计图纸
- 对象 = 根据图纸造出来的真实汽车
"""

# 最简单的类
class Dog:
    """狗的类"""
    pass  # pass 表示暂时什么都不做

# 创建对象（实例化）
my_dog = Dog()
your_dog = Dog()

print(f"my_dog 是 Dog 类的实例: {isinstance(my_dog, Dog)}")
print(f"my_dog 和 your_dog 是不同的对象: {my_dog is not your_dog}")


# ============================================
# 第二部分：类的属性（数据）
# ============================================

print("\n" + "=" * 60)
print("第二部分：类的属性")
print("=" * 60)

class Dog2:
    """带属性的狗类"""
    
    # 1. 类属性（所有对象共享）
    species = "犬科动物"
    
    # 2. 构造函数 __init__（创建对象时自动调用）
    def __init__(self, name, age):
        """
        初始化方法
        self 代表对象自己
        name 和 age 是我们传入的参数
        """
        # 实例属性（每个对象独有）
        self.name = name
        self.age = age

# 创建对象
dog1 = Dog2("旺财", 3)
dog2 = Dog2("小白", 5)

print(f"\n狗1: 名字={dog1.name}, 年龄={dog1.age}, 种类={dog1.species}")
print(f"狗2: 名字={dog2.name}, 年龄={dog2.age}, 种类={dog2.species}")

# 类属性 vs 实例属性
print(f"\n类属性（共享）: {Dog2.species}")
print(f"实例属性（独有）: dog1.name={dog1.name}, dog2.name={dog2.name}")


# ============================================
# 第三部分：类的方法（行为）
# ============================================

print("\n" + "=" * 60)
print("第三部分：类的方法")
print("=" * 60)

class Dog3:
    """带方法的狗类"""
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    # 1. 实例方法（最常用）
    def bark(self):
        """狗叫的方法"""
        return f"{self.name} 说: 汪汪汪！"
    
    def get_info(self):
        """获取狗的信息"""
        return f"我是 {self.name}，今年 {self.age} 岁"
    
    def birthday(self):
        """过生日，年龄+1"""
        self.age += 1
        return f"{self.name} 过生日了！现在 {self.age} 岁了"

# 使用方法
dog = Dog3("旺财", 3)
print(f"\n{dog.bark()}")
print(f"{dog.get_info()}")
print(f"{dog.birthday()}")
print(f"{dog.get_info()}")


# ============================================
# 第四部分：实战 - 爬虫类
# ============================================

print("\n" + "=" * 60)
print("第四部分：实战 - 简化的爬虫类")
print("=" * 60)

import requests

class SimpleCrawler:
    """简单的爬虫类"""
    
    def __init__(self, base_url):
        """
        初始化爬虫
        参数:
            base_url: 基础 URL
        """
        self.base_url = base_url
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
        }
        self.data_list = []  # 存储爬取的数据
    
    def fetch(self, path=""):
        """
        抓取数据
        参数:
            path: URL 路径
        返回:
            响应的 JSON 数据
        """
        url = self.base_url + path
        print(f"正在访问: {url}")
        
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"抓取失败: {e}")
            return None
    
    def save_data(self, data):
        """
        保存数据
        参数:
            data: 要保存的数据
        """
        if data:
            self.data_list.append(data)
            print(f"✅ 数据已保存，当前共 {len(self.data_list)} 条")
    
    def get_total(self):
        """获取总数据量"""
        return len(self.data_list)

# 使用爬虫类
print("\n--- 使用爬虫类示例 ---")
crawler = SimpleCrawler("https://api.github.com")

# 调用方法
data = crawler.fetch("/zen")
if data:
    print(f"获取到的数据: {data}")

# 查看属性
print(f"基础 URL: {crawler.base_url}")
print(f"已保存数据量: {crawler.get_total()}")


# ============================================
# 第五部分：完整的爬虫类示例
# ============================================

print("\n" + "=" * 60)
print("第五部分：完整的 AJAX 爬虫类")
print("=" * 60)

class AjaxCrawler:
    """完整的 AJAX 爬虫类"""
    
    def __init__(self, name="默认爬虫"):
        """
        初始化爬虫
        参数:
            name: 爬虫名称
        """
        self.name = name
        self.session = requests.Session()  # 使用 Session 保持连接
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
            'Accept': 'application/json'
        }
        self.data_count = 0  # 计数器
    
    def set_headers(self, headers):
        """
        设置请求头
        参数:
            headers: 字典格式的请求头
        """
        self.headers.update(headers)
        print(f"✅ 请求头已更新")
    
    def fetch_data(self, url, params=None):
        """
        抓取数据
        参数:
            url: 请求地址
            params: URL 参数（字典）
        返回:
            JSON 数据
        """
        print(f"\n[{self.name}] 正在抓取数据...")
        print(f"URL: {url}")
        
        try:
            response = self.session.get(
                url, 
                params=params, 
                headers=self.headers,
                timeout=10
            )
            
            response.raise_for_status()
            data = response.json()
            self.data_count += 1
            
            print(f"✅ 抓取成功！（第 {self.data_count} 次）")
            return data
            
        except Exception as e:
            print(f"❌ 抓取失败: {e}")
            return None
    
    def fetch_multiple_pages(self, url, start_page=1, end_page=3):
        """
        抓取多页数据
        参数:
            url: 基础 URL
            start_page: 起始页
            end_page: 结束页
        返回:
            所有数据的列表
        """
        all_data = []
        
        print(f"\n开始抓取第 {start_page}-{end_page} 页...")
        
        for page in range(start_page, end_page + 1):
            params = {'page': page}
            data = self.fetch_data(url, params)
            
            if data:
                all_data.append(data)
        
        print(f"\n🎉 完成！共抓取 {len(all_data)} 页数据")
        return all_data
    
    def get_stats(self):
        """获取统计信息"""
        return {
            '爬虫名称': self.name,
            '抓取次数': self.data_count
        }

# 使用完整的爬虫类
print("\n--- 使用完整爬虫类 ---")

# 1. 创建爬虫对象
crawler = AjaxCrawler(name="GitHub爬虫")

# 2. 设置自定义请求头
crawler.set_headers({
    'Referer': 'https://github.com'
})

# 3. 抓取单个数据
repo_data = crawler.fetch_data(
    "https://api.github.com/search/repositories",
    params={'q': 'python', 'per_page': 3}
)

if repo_data:
    print(f"\n找到 {repo_data.get('total_count', 0)} 个仓库")
    items = repo_data.get('items', [])
    for i, repo in enumerate(items[:3], 1):
        print(f"{i}. {repo['name']} - ⭐ {repo['stargazers_count']}")

# 4. 查看统计信息
stats = crawler.get_stats()
print(f"\n统计信息: {stats}")


# ============================================
# 第六部分：类的高级特性
# ============================================

print("\n" + "=" * 60)
print("第六部分：类的高级特性")
print("=" * 60)

class AdvancedCrawler:
    """高级爬虫类 - 演示更多特性"""
    
    # 类属性
    total_crawlers = 0  # 记录创建了多少个爬虫
    
    def __init__(self, name):
        self.name = name
        self.request_count = 0
        # 每创建一个对象，类属性 +1
        AdvancedCrawler.total_crawlers += 1
    
    # 实例方法
    def crawl(self):
        self.request_count += 1
        return f"{self.name} 完成第 {self.request_count} 次请求"
    
    # 类方法（使用 @classmethod 装饰器）
    @classmethod
    def get_total_crawlers(cls):
        """获取创建的爬虫总数"""
        return f"总共创建了 {cls.total_crawlers} 个爬虫"
    
    # 静态方法（使用 @staticmethod 装饰器）
    @staticmethod
    def is_valid_url(url):
        """检查 URL 是否有效"""
        return url.startswith('http://') or url.startswith('https://')
    
    # 特殊方法（魔法方法）
    def __str__(self):
        """打印对象时调用"""
        return f"爬虫[{self.name}] - 请求次数: {self.request_count}"
    
    def __len__(self):
        """len(对象) 时调用"""
        return self.request_count

# 使用高级特性
print("\n--- 高级特性演示 ---")

crawler1 = AdvancedCrawler("爬虫1")
crawler2 = AdvancedCrawler("爬虫2")

print(crawler1.crawl())
print(crawler1.crawl())
print(crawler2.crawl())

# 类方法
print(f"\n{AdvancedCrawler.get_total_crawlers()}")

# 静态方法
print(f"URL 有效性: {AdvancedCrawler.is_valid_url('https://example.com')}")

# 特殊方法
print(f"\n{crawler1}")  # 调用 __str__
print(f"crawler1 的长度: {len(crawler1)}")  # 调用 __len__


# ============================================
# 总结：类的使用步骤
# ============================================

print("\n" + "=" * 60)
print("📚 总结：如何使用类")
print("=" * 60)

summary = """
1️⃣ 定义类（创建模板）:
   class MyClass:
       def __init__(self, param):
           self.attribute = param
       
       def method(self):
           return self.attribute

2️⃣ 创建对象（实例化）:
   obj = MyClass("值")

3️⃣ 访问属性:
   print(obj.attribute)

4️⃣ 调用方法:
   result = obj.method()

5️⃣ 修改属性:
   obj.attribute = "新值"

💡 为什么要用类？
- ✅ 组织代码：把相关的数据和函数放在一起
- ✅ 复用代码：创建多个相似的对象
- ✅ 易于维护：修改类定义，所有对象都受影响
- ✅ 模块化：每个类负责一个功能

🎯 爬虫类的优势：
- 把 URL、headers、session 等数据组织在一起
- 把 fetch、save、parse 等方法组织在一起
- 可以创建多个爬虫对象，互不干扰
- 代码更清晰、更易于扩展
"""

print(summary)


# ============================================
# 实践练习
# ============================================

print("\n" + "=" * 60)
print("🎯 实践练习")
print("=" * 60)

print("""
练习1: 创建一个学生类
class Student:
    def __init__(self, name, age, grade):
        # 你的代码
        pass
    
    def study(self, subject):
        # 你的代码
        pass
    
    def get_info(self):
        # 你的代码
        pass

练习2: 创建一个简单的数据存储类
class DataStore:
    def __init__(self):
        # 初始化一个列表存储数据
        pass
    
    def add(self, item):
        # 添加数据
        pass
    
    def get_all(self):
        # 获取所有数据
        pass
    
    def count(self):
        # 返回数据数量
        pass

练习3: 改进 SimpleCrawler 类
- 添加一个方法：fetch_multiple_urls(urls) 
- 添加一个方法：save_to_file(filename)
- 添加一个属性：记录成功和失败的次数
""")

print("\n如果需要查看答案或有疑问，随时问我！")


