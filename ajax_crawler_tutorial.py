"""
AJAX 爬虫完整教程
作者：AI 助手
日期：2025-11-04

本教程包含三种处理 AJAX 请求的方法：
1. 直接请求 API 接口（推荐）
2. 使用 Selenium 模拟浏览器
3. 分析 XHR 请求并复制
"""

import requests
import json
from typing import Dict, List
import time


# ============================================
# 方法 1: 直接请求 AJAX 接口（最推荐）
# ============================================

def method1_direct_api():
    """
    直接分析并请求 AJAX 接口
    这是最高效的方法！
    
    步骤：
    1. 打开网页，按 F12 打开开发者工具
    2. 切换到 Network（网络）选项卡
    3. 筛选 XHR 或 Fetch 请求
    4. 刷新页面，找到数据请求
    5. 复制请求 URL 和参数
    """
    
    print("=" * 60)
    print("方法 1: 直接请求 AJAX 接口")
    print("=" * 60)
    
    # 示例：豆瓣电影（仅作教学演示）
    url = "https://movie.douban.com/j/chart/top_list"
    
    # 请求参数（从开发者工具中复制）
    params = {
        'type': '24',
        'interval_id': '100:90',
        'action': '',
        'start': '0',
        'limit': '20'
    }
    
    # 请求头（模拟浏览器）
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Referer': 'https://movie.douban.com/typerank',
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'X-Requested-With': 'XMLHttpRequest'  # AJAX 请求的标识
    }
    
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        
        # 直接获取 JSON 数据
        data = response.json()
        
        print(f"✅ 成功获取数据，共 {len(data)} 条记录")
        print("\n前 3 条数据预览：")
        for i, item in enumerate(data[:3], 1):
            print(f"{i}. {item}")
        
        return data
        
    except Exception as e:
        print(f"❌ 请求失败: {e}")
        return None


# ============================================
# 方法 2: 分析真实 AJAX 请求
# ============================================

class AjaxCrawler:
    """AJAX 爬虫类 - 处理复杂的 AJAX 请求"""
    
    def __init__(self):
        self.session = requests.Session()
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'application/json, text/javascript, */*; q=0.01',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'X-Requested-With': 'XMLHttpRequest'
        }
    
    def fetch_ajax_data(self, url: str, params: Dict = None, 
                       method: str = 'GET', data: Dict = None) -> Dict:
        """
        通用 AJAX 请求方法
        
        Args:
            url: 请求地址
            params: URL 参数
            method: 请求方法（GET/POST）
            data: POST 数据
        
        Returns:
            JSON 数据
        """
        try:
            if method.upper() == 'GET':
                response = self.session.get(
                    url, 
                    params=params, 
                    headers=self.headers,
                    timeout=10
                )
            else:
                response = self.session.post(
                    url, 
                    data=data, 
                    headers=self.headers,
                    timeout=10
                )
            
            response.raise_for_status()
            return response.json()
            
        except requests.exceptions.RequestException as e:
            print(f"❌ 请求错误: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"❌ JSON 解析错误: {e}")
            print(f"响应内容: {response.text[:200]}")
            return None
    
    def fetch_paginated_data(self, base_url: str, total_pages: int, 
                           page_size: int = 20) -> List[Dict]:
        """
        爬取分页的 AJAX 数据
        
        Args:
            base_url: 基础 URL
            total_pages: 总页数
            page_size: 每页数量
        
        Returns:
            所有数据列表
        """
        all_data = []
        
        print(f"\n开始爬取 {total_pages} 页数据...")
        
        for page in range(1, total_pages + 1):
            print(f"正在爬取第 {page}/{total_pages} 页...")
            
            params = {
                'page': page,
                'limit': page_size
            }
            
            data = self.fetch_ajax_data(base_url, params=params)
            
            if data:
                all_data.extend(data)
                print(f"✅ 第 {page} 页获取成功，获得 {len(data)} 条数据")
            else:
                print(f"❌ 第 {page} 页获取失败")
            
            # 礼貌性延迟，避免请求过快
            time.sleep(1)
        
        print(f"\n🎉 总计获取 {len(all_data)} 条数据")
        return all_data


# ============================================
# 方法 3: 使用 Selenium 处理复杂 AJAX
# ============================================

def method3_selenium_example():
    """
    使用 Selenium 处理复杂的 AJAX 请求
    适用于：
    - 加密的 API
    - 需要登录的网站
    - 动态生成的数据
    """
    
    print("\n" + "=" * 60)
    print("方法 3: 使用 Selenium（需要先安装）")
    print("=" * 60)
    
    print("""
安装命令：
pip install selenium

使用示例：
    """)
    
    example_code = '''
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# 创建浏览器实例
driver = webdriver.Chrome()  # 或 Firefox()

try:
    # 访问网页
    driver.get("https://example.com")
    
    # 等待 AJAX 加载完成（等待特定元素出现）
    wait = WebDriverWait(driver, 10)
    element = wait.until(
        EC.presence_of_element_located((By.CLASS_NAME, "data-item"))
    )
    
    # 滚动加载更多（如果需要）
    for i in range(5):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
    
    # 获取页面源代码或元素
    html = driver.page_source
    
    # 或者直接获取元素
    items = driver.find_elements(By.CLASS_NAME, "data-item")
    for item in items:
        title = item.find_element(By.CLASS_NAME, "title").text
        print(title)
    
finally:
    driver.quit()
'''
    
    print(example_code)


# ============================================
# 实战技巧
# ============================================

def ajax_crawling_tips():
    """AJAX 爬虫的实战技巧"""
    
    print("\n" + "=" * 60)
    print("🎯 AJAX 爬虫实战技巧")
    print("=" * 60)
    
    tips = """
1️⃣ 如何找到 AJAX 请求：
   - 打开开发者工具（F12）
   - 切换到 Network（网络）标签
   - 勾选 "Preserve log"（保留日志）
   - 筛选 XHR 或 Fetch 类型
   - 操作网页，观察新出现的请求
   - 点击请求查看 Headers、Preview、Response

2️⃣ 分析请求参数：
   - Request URL: 请求地址
   - Request Method: GET 还是 POST
   - Query String Parameters: URL 参数
   - Form Data: POST 表单数据
   - Request Headers: 请求头（重点关注 User-Agent、Referer、Cookie）

3️⃣ 常见的 AJAX 响应格式：
   - JSON（最常见）
   - XML
   - HTML 片段
   - 纯文本

4️⃣ 处理反爬虫：
   - 添加完整的 Headers（User-Agent、Referer 等）
   - 使用 Session 保持 Cookie
   - 添加随机延迟
   - 使用代理 IP
   - 分析请求签名算法

5️⃣ 调试技巧：
   - 使用 Postman 测试 API
   - 复制为 cURL，转换为 Python 代码
   - 打印响应状态码和内容
   - 检查响应头中的 Content-Type

6️⃣ 性能优化：
   - 使用 Session 复用连接
   - 异步请求（aiohttp）
   - 控制并发数量
   - 缓存已获取的数据
"""
    
    print(tips)


# ============================================
# 真实案例：抓取某个 API
# ============================================

def real_world_example():
    """真实案例演示"""
    
    print("\n" + "=" * 60)
    print("💡 真实案例：模拟 AJAX 请求")
    print("=" * 60)
    
    # 示例：GitHub API（公开 API）
    url = "https://api.github.com/search/repositories"
    
    params = {
        'q': 'python crawler',
        'sort': 'stars',
        'order': 'desc',
        'per_page': 5
    }
    
    headers = {
        'Accept': 'application/vnd.github.v3+json',
        'User-Agent': 'Mozilla/5.0'
    }
    
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        print(f"\n✅ 找到 {data['total_count']} 个相关仓库")
        print("\n最受欢迎的 5 个 Python 爬虫项目：\n")
        
        for i, repo in enumerate(data['items'], 1):
            print(f"{i}. {repo['name']}")
            print(f"   ⭐ Stars: {repo['stargazers_count']}")
            print(f"   📝 描述: {repo['description']}")
            print(f"   🔗 链接: {repo['html_url']}")
            print()
        
    except Exception as e:
        print(f"❌ 请求失败: {e}")


# ============================================
# 主函数
# ============================================

def main():
    """主函数 - 运行所有示例"""
    
    print("\n🚀 AJAX 爬虫完整教程\n")
    
    # 方法 1：直接请求 API
    # method1_direct_api()
    
    # 方法 2：使用爬虫类
    # crawler = AjaxCrawler()
    # data = crawler.fetch_ajax_data("your_api_url_here")
    
    # 方法 3：Selenium 示例
    method3_selenium_example()
    
    # 实战技巧
    ajax_crawling_tips()
    
    # 真实案例
    real_world_example()
    
    print("\n" + "=" * 60)
    print("📚 下一步学习建议：")
    print("=" * 60)
    print("""
1. 找一个你感兴趣的网站
2. 打开开发者工具，找到 AJAX 请求
3. 复制请求信息（URL、Headers、参数）
4. 使用本教程的方法尝试爬取
5. 遇到问题就问我！
    """)


if __name__ == "__main__":
    main()


