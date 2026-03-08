import requests

def check_api():
    # 检查新浪财经API
    url = "https://hq.sinajs.cn/list=sh000001,sz399001"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    response = requests.get(url, headers=headers)
    print("新浪财经API响应:")
    print(f"状态码: {response.status_code}")
    print(f"编码: {response.encoding}")
    print(f"内容: {response.text}")
    
    # 检查腾讯证券API
    url = "https://qt.gtimg.cn/q=sh000001,sz399001"
    response = requests.get(url, headers=headers)
    print("\n腾讯证券API响应:")
    print(f"状态码: {response.status_code}")
    print(f"编码: {response.encoding}")
    print(f"内容: {response.text}")

if __name__ == "__main__":
    check_api()