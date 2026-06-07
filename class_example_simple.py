"""
最简单的类使用示例 - 5分钟快速入门
"""

import requests

# ============================================
# 对比：不用类 vs 用类
# ============================================

print("=" * 60)
print("对比：不用类 vs 用类")
print("=" * 60)

# ❌ 不用类：代码混乱，难以维护
print("\n❌ 不用类的方式：")

url1 = "https://api.github.com/search/repositories"
headers1 = {'User-Agent': 'Mozilla/5.0'}
params1 = {'q': 'python', 'per_page': 5}

response1 = requests.get(url1, headers=headers1, params=params1)
data1 = response1.json()

url2 = "https://api.github.com/search/users"  
headers2 = {'User-Agent': 'Mozilla/5.0'}  # 重复代码
params2 = {'q': 'python', 'per_page': 5}

response2 = requests.get(url2, headers=headers2, params=params2)
data2 = response2.json()

print("需要重复写很多代码...")


# ✅ 用类：代码清晰，易于复用
print("\n✅ 使用类的方式：")

class GitHubCrawler:
    """GitHub 爬虫类"""
    
    def __init__(self):
        """初始化（创建对象时自动调用）"""
        self.base_url = "https://api.github.com"
        self.headers = {'User-Agent': 'Mozilla/5.0'}
    
    def search_repos(self, keyword, limit=5):
        """搜索仓库"""
        url = f"{self.base_url}/search/repositories"
        params = {'q': keyword, 'per_page': limit}
        response = requests.get(url, headers=self.headers, params=params)
        return response.json()
    
    def search_users(self, keyword, limit=5):
        """搜索用户"""
        url = f"{self.base_url}/search/users"
        params = {'q': keyword, 'per_page': limit}
        response = requests.get(url, headers=self.headers, params=params)
        return response.json()

# 创建爬虫对象
crawler = GitHubCrawler()

# 调用方法
repos = crawler.search_repos('python', 5)
users = crawler.search_users('python', 5)

print("代码简洁，易于维护！")


# ============================================
# 类的三大要素
# ============================================

print("\n" + "=" * 60)
print("类的三大要素")
print("=" * 60)

class AjaxCrawler:
    """AJAX 爬虫类 - 完整示例"""
    
    # 1️⃣ 初始化方法 __init__（构造函数）
    def __init__(self, name):
        """
        创建对象时自动调用
        self 代表对象自己
        """
        print(f"\n✨ 创建爬虫对象: {name}")
        
        # 2️⃣ 属性（数据）
        self.name = name                    # 爬虫名称
        self.session = requests.Session()   # 会话对象
        self.count = 0                      # 请求计数
        self.headers = {
            'User-Agent': 'Mozilla/5.0',
            'Accept': 'application/json'
        }
    
    # 3️⃣ 方法（行为/功能）
    def fetch(self, url, params=None):
        """抓取数据"""
        self.count += 1  # 使用 self 访问属性
        print(f"\n[{self.name}] 第 {self.count} 次请求")
        print(f"URL: {url}")
        
        try:
            response = self.session.get(
                url, 
                params=params,
                headers=self.headers,
                timeout=10
            )
            data = response.json()
            print(f"✅ 成功获取数据")
            return data
        except Exception as e:
            print(f"❌ 失败: {e}")
            return None
    
    def show_stats(self):
        """显示统计信息"""
        print(f"\n📊 [{self.name}] 统计:")
        print(f"   总请求次数: {self.count}")


# 使用示例
print("\n--- 创建并使用爬虫对象 ---")

# 第1步: 创建对象（实例化）
crawler1 = AjaxCrawler("爬虫A")
crawler2 = AjaxCrawler("爬虫B")

# 第2步: 调用方法
data1 = crawler1.fetch(
    "https://api.github.com/zen"
)

data2 = crawler2.fetch(
    "https://api.github.com/octocat"
)

# 第3步: 访问属性
print(f"\n访问属性:")
print(f"crawler1.name = {crawler1.name}")
print(f"crawler1.count = {crawler1.count}")

# 第4步: 查看统计
crawler1.show_stats()
crawler2.show_stats()


# ============================================
# 为什么爬虫要用类？
# ============================================

print("\n" + "=" * 60)
print("为什么爬虫要用类？")
print("=" * 60)

print("""
1️⃣ 数据组织更清晰
   ✅ URL、headers、session 等都放在一起
   ❌ 不用类：变量散落各处
   
2️⃣ 代码复用更方便
   ✅ 一次定义，多次使用
   ❌ 不用类：重复写相同代码
   
3️⃣ 状态管理更容易
   ✅ self.count 自动计数
   ❌ 不用类：需要全局变量
   
4️⃣ 创建多个爬虫互不干扰
   ✅ crawler1 和 crawler2 独立工作
   ❌ 不用类：很难管理多个爬虫
""")


# ============================================
# 实战：完整的爬虫类
# ============================================

print("\n" + "=" * 60)
print("实战：完整的爬虫类")
print("=" * 60)

class ProductCrawler:
    """商品爬虫 - 实战示例"""
    
    def __init__(self, site_name):
        """初始化"""
        self.site_name = site_name
        self.products = []  # 存储商品列表
        self.session = requests.Session()
        self.headers = {
            'User-Agent': 'Mozilla/5.0'
        }
    
    def fetch_page(self, page):
        """抓取某一页的商品"""
        print(f"\n抓取第 {page} 页...")
        # 这里是示例，实际需要填写真实的 API
        # url = f"https://api.example.com/products?page={page}"
        # data = self.session.get(url, headers=self.headers).json()
        # return data
        return {'items': [f'商品{page}-{i}' for i in range(1, 4)]}
    
    def crawl_multiple_pages(self, start, end):
        """抓取多页商品"""
        print(f"\n开始抓取 {start} 到 {end} 页...")
        
        for page in range(start, end + 1):
            data = self.fetch_page(page)
            items = data.get('items', [])
            self.products.extend(items)  # 添加到商品列表
        
        print(f"✅ 完成！共抓取 {len(self.products)} 个商品")
    
    def save_to_file(self, filename):
        """保存到文件"""
        with open(filename, 'w', encoding='utf-8') as f:
            for product in self.products:
                f.write(str(product) + '\n')
        print(f"✅ 已保存到 {filename}")
    
    def get_summary(self):
        """获取摘要"""
        return {
            '网站': self.site_name,
            '商品数量': len(self.products)
        }

# 使用商品爬虫
print("\n--- 使用商品爬虫 ---")

crawler = ProductCrawler("某电商网站")
crawler.crawl_multiple_pages(1, 3)
print(f"\n摘要: {crawler.get_summary()}")
# crawler.save_to_file("products.txt")


# ============================================
# 总结
# ============================================

print("\n" + "=" * 60)
print("📝 总结：类的使用步骤")
print("=" * 60)

print("""
1️⃣ 定义类
   class 类名:
       def __init__(self, 参数):
           self.属性 = 参数
       
       def 方法名(self):
           # 使用 self.属性
           pass

2️⃣ 创建对象
   对象名 = 类名(参数)

3️⃣ 使用对象
   对象名.方法()
   对象名.属性

💡 记住：
   - self 代表对象自己
   - __init__ 是初始化方法
   - 方法的第一个参数必须是 self
   - 访问属性和方法都用 self.xxx
""")

print("\n运行 python class_tutorial.py 查看更详细的教程！")


