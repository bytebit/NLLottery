import requests

def get_stock_data():
    """从腾讯证券API获取上证指数和深证成指数据"""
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
    """主函数"""
    try:
        stock_data = get_stock_data()
        print("获取股票指数数据:")
        print(f"上证指数: {stock_data.get('上证指数', '未获取到')}")
        print(f"深证成指: {stock_data.get('深证成指', '未获取到')}")
    except Exception as e:
        print(f"获取数据失败: {e}")

if __name__ == "__main__":
    main()