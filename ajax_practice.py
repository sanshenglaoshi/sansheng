"""
AJAX 爬虫实战练习
请在这里填写你要爬取的 AJAX 请求信息
"""

import requests
import json


# ============================================
# 第一步：填写你的 AJAX 请求信息
# ============================================

# TODO: 从浏览器开发者工具中复制这些信息

# 1. AJAX 请求的 URL
TARGET_URL = "在这里填写你的 AJAX 请求 URL"

# 2. 请求方法（GET 或 POST）
REQUEST_METHOD = "GET"  # 或 "POST"

# 3. URL 参数（如果是 GET 请求）
PARAMS = {
    # 示例：
    # 'page': 1,
    # 'size': 20,
    # 'keyword': 'python'
}

# 4. 表单数据（如果是 POST 请求）
POST_DATA = {
    # 示例：
    # 'username': 'test',
    # 'password': '123456'
}

# 5. 请求头（从开发者工具中复制）
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'Referer': '在这里填写来源页面 URL',
    'X-Requested-With': 'XMLHttpRequest',
    # 如果需要 Cookie，在这里添加：
    # 'Cookie': 'your_cookie_here'
}


# ============================================
# 第二步：编写爬取函数
# ============================================

def fetch_ajax_data():
    """
    爬取 AJAX 数据
    """
    
    print("🚀 开始爬取 AJAX 数据...")
    print(f"📍 目标 URL: {TARGET_URL}")
    print(f"📋 请求方法: {REQUEST_METHOD}")
    print("-" * 60)
    
    try:
        # 发送请求
        if REQUEST_METHOD.upper() == "GET":
            response = requests.get(
                TARGET_URL,
                params=PARAMS,
                headers=HEADERS,
                timeout=10
            )
        else:  # POST
            response = requests.post(
                TARGET_URL,
                data=POST_DATA,
                headers=HEADERS,
                timeout=10
            )
        
        # 检查响应状态
        print(f"📊 响应状态码: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ 请求成功！")
            
            # 尝试解析 JSON
            try:
                data = response.json()
                print(f"📦 数据类型: JSON")
                print(f"📝 数据内容预览:\n")
                print(json.dumps(data, indent=2, ensure_ascii=False)[:500])
                print("...")
                
                return data
                
            except json.JSONDecodeError:
                # 如果不是 JSON，打印原始文本
                print(f"📦 数据类型: 文本")
                print(f"📝 数据内容预览:\n")
                print(response.text[:500])
                print("...")
                
                return response.text
        
        else:
            print(f"❌ 请求失败: HTTP {response.status_code}")
            print(f"错误信息: {response.text[:200]}")
            return None
    
    except requests.exceptions.Timeout:
        print("❌ 请求超时！请检查网络连接或增加超时时间")
        return None
    
    except requests.exceptions.ConnectionError:
        print("❌ 连接错误！请检查 URL 是否正确")
        return None
    
    except Exception as e:
        print(f"❌ 发生错误: {type(e).__name__}")
        print(f"错误详情: {e}")
        return None


# ============================================
# 第三步：数据处理
# ============================================

def process_data(data):
    """
    处理爬取到的数据
    根据实际数据结构进行修改
    """
    
    if data is None:
        print("⚠️ 没有数据可处理")
        return
    
    print("\n" + "=" * 60)
    print("📊 开始处理数据...")
    print("=" * 60)
    
    # TODO: 根据你的数据结构处理
    # 示例：
    if isinstance(data, dict):
        print(f"字典键: {list(data.keys())}")
        
        # 如果数据在某个键下
        # items = data.get('data', []) or data.get('list', []) or data.get('items', [])
        # for item in items:
        #     print(item)
    
    elif isinstance(data, list):
        print(f"列表长度: {len(data)}")
        # for item in data:
        #     print(item)
    
    # 保存数据
    save_data(data)


def save_data(data, filename="ajax_data.json"):
    """
    保存数据到文件
    """
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            if isinstance(data, (dict, list)):
                json.dump(data, f, ensure_ascii=False, indent=2)
            else:
                f.write(str(data))
        
        print(f"✅ 数据已保存到: {filename}")
    
    except Exception as e:
        print(f"❌ 保存失败: {e}")


# ============================================
# 调试助手
# ============================================

def debug_request():
    """
    调试请求信息
    帮助你检查配置是否正确
    """
    
    print("\n" + "=" * 60)
    print("🔍 请求信息检查")
    print("=" * 60)
    
    print(f"\n1️⃣ URL: {TARGET_URL}")
    if TARGET_URL == "在这里填写你的 AJAX 请求 URL":
        print("   ⚠️ 警告: 请填写实际的 URL！")
    
    print(f"\n2️⃣ 请求方法: {REQUEST_METHOD}")
    
    print(f"\n3️⃣ 参数:")
    if REQUEST_METHOD.upper() == "GET" and PARAMS:
        for key, value in PARAMS.items():
            print(f"   - {key}: {value}")
    elif REQUEST_METHOD.upper() == "POST" and POST_DATA:
        for key, value in POST_DATA.items():
            print(f"   - {key}: {value}")
    else:
        print("   (无参数)")
    
    print(f"\n4️⃣ 请求头:")
    for key, value in HEADERS.items():
        if len(str(value)) > 50:
            print(f"   - {key}: {str(value)[:50]}...")
        else:
            print(f"   - {key}: {value}")
    
    print("\n" + "=" * 60)
    
    # 询问是否继续
    answer = input("\n配置检查完毕，是否继续执行爬取？(y/n): ")
    return answer.lower() == 'y'


# ============================================
# 主函数
# ============================================

def main():
    """
    主函数
    """
    
    print("\n" + "=" * 60)
    print("🕷️  AJAX 爬虫实战练习")
    print("=" * 60)
    
    print("""
使用步骤：
1. 打开目标网站，按 F12 打开开发者工具
2. 切换到 Network（网络）标签
3. 筛选 XHR 或 Fetch 请求
4. 操作网页，找到你要的数据请求
5. 点击请求，复制以下信息：
   - Request URL（请求地址）
   - Request Method（请求方法）
   - Query String Parameters 或 Form Data（参数）
   - Request Headers（请求头）
6. 填写到本文件的配置区域
7. 运行本程序
    """)
    
    # 调试检查
    if not debug_request():
        print("👋 程序已取消")
        return
    
    # 爬取数据
    data = fetch_ajax_data()
    
    # 处理数据
    if data:
        process_data(data)
        print("\n🎉 爬取完成！")
    else:
        print("\n❌ 爬取失败，请检查配置")


if __name__ == "__main__":
    main()


