import requests

def get_sina_stock_data():
    # 新浪财经API
    url = "https://hq.sinajs.cn/list=sh000001,sz399001"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    response = requests.get(url, headers=headers)
    response.encoding = 'gb2312'
    
    stock_data = {}
    text = response.text
    
    # 解析上证指数
    import re
    sh_match = re.search(r'sh000001="[^,]+,[^,]+,[^,]+,([^,]+)', text)
    if sh_match:
        stock_data['上证指数'] = sh_match.group(1)
    
    # 解析深证成指
    sz_match = re.search(r'sz399001="[^,]+,[^,]+,[^,]+,([^,]+)', text)
    if sz_match:
        stock_data['深证成指'] = sz_match.group(1)
    
    return stock_data

def get_qq_stock_data():
    # 腾讯证券API
    url = "https://qt.gtimg.cn/q=sh000001,sz399001"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    response = requests.get(url, headers=headers)
    response.encoding = 'gbk'  # 腾讯使用GBK编码
    
    stock_data = {}
    text = response.text
    
    # 解析上证指数
    import re
    sh_match = re.search(r'v_sh000001="[^~]+~[^~]+~[^~]+~([^~]+)', text)
    if sh_match:
        stock_data['上证指数'] = sh_match.group(1)
    
    # 解析深证成指
    sz_match = re.search(r'v_sz399001="[^~]+~[^~]+~[^~]+~([^~]+)', text)
    if sz_match:
        stock_data['深证成指'] = sz_match.group(1)
    
    return stock_data

def main():
    print("从新浪财经API获取数据:")
    sina_data = get_sina_stock_data()
    print(f"上证指数: {sina_data.get('上证指数', '未获取到')}")
    print(f"深证成指: {sina_data.get('深证成指', '未获取到')}")
    
    print("\n从腾讯证券API获取数据:")
    qq_data = get_qq_stock_data()
    print(f"上证指数: {qq_data.get('上证指数', '未获取到')}")
    print(f"深证成指: {qq_data.get('深证成指', '未获取到')}")

if __name__ == "__main__":
    main()