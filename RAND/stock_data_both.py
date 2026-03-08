import requests
from pytdx.hq import TdxHq_API

def get_pytdx_stock_data():
    """使用pytdx获取股票数据"""
    api = TdxHq_API()
    
    # 尝试多个服务器地址
    servers = [
        ('119.147.212.81', 7709),  # 招商证券深圳行情
        ('221.231.141.60', 7709),  # 华泰证券(南京电信)
        ('101.227.73.20', 7709),   # 华泰证券(上海电信)
        ('101.227.77.254', 7709),  # 华泰证券(上海电信二)
        ('14.215.128.18', 7709),   # 华泰证券(深圳电信)
        ('59.173.18.140', 7709),   # 华泰证券(武汉电信)
        ('60.28.23.80', 7709),     # 华泰证券(天津联通)
        ('218.60.29.136', 7709),   # 华泰证券(沈阳联通)
        ('122.192.35.44', 7709)    # 华泰证券(南京联通)
    ]
    
    connected = False
    for server in servers:
        try:
            connected = api.connect(server[0], server[1])
            if connected:
                print(f"pytdx成功连接到服务器: {server[0]}:{server[1]}")
                break
        except Exception as e:
            print(f"连接服务器 {server[0]}:{server[1]} 失败: {e}")
            continue
    
    if not connected:
        raise Exception("pytdx连接服务器失败")
    
    try:
        # 获取上证指数 (000001) 和深证成指 (399001) 的数据
        # 市场代码: 0=深圳, 1=上海
        # 上证指数属于上海市场
        sh_data = api.get_security_quotes([(1, '000001')])[0]
        # 深证成指属于深圳市场
        sz_data = api.get_security_quotes([(0, '399001')])[0]
        
        stock_data = {
            '上证指数': sh_data['price'],
            '深证成指': sz_data['price']
        }
        
        return stock_data
    finally:
        # 断开连接
        api.disconnect()

def get_qq_stock_data():
    """从腾讯证券API获取股票数据"""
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
        stock_data['上证指数'] = float(sh_match.group(1))
    
    # 解析深证成指
    sz_match = re.search(r'v_sz399001="[^~]+~[^~]+~[^~]+~([^~]+)', text)
    if sz_match:
        stock_data['深证成指'] = float(sz_match.group(1))
    
    return stock_data

def main():
    """主函数"""
    pytdx_data = {}
    
    # 尝试从pytdx获取数据
    try:
        print("从pytdx获取数据:")
        pytdx_data = get_pytdx_stock_data()
        print(f"上证指数: {pytdx_data.get('上证指数', '未获取到')}")
        print(f"深证成指: {pytdx_data.get('深证成指', '未获取到')}")
    except Exception as e:
        print(f"pytdx获取数据失败: {e}")
    
    # 从腾讯证券获取数据
    try:
        print("\n从腾讯证券获取数据:")
        qq_data = get_qq_stock_data()
        print(f"上证指数: {qq_data.get('上证指数', '未获取到')}")
        print(f"深证成指: {qq_data.get('深证成指', '未获取到')}")
        
        # 比较数据是否相同
        print("\n数据比较:")
        if '上证指数' in pytdx_data and '上证指数' in qq_data:
            if abs(pytdx_data['上证指数'] - qq_data['上证指数']) < 0.01:
                print("上证指数数据一致")
            else:
                print(f"上证指数数据不一致: pytdx={pytdx_data['上证指数']}, 腾讯={qq_data['上证指数']}")
        elif '上证指数' in qq_data:
            print("pytdx未获取到上证指数数据")
        
        if '深证成指' in pytdx_data and '深证成指' in qq_data:
            if abs(pytdx_data['深证成指'] - qq_data['深证成指']) < 0.01:
                print("深证成指数据一致")
            else:
                print(f"深证成指数据不一致: pytdx={pytdx_data['深证成指']}, 腾讯={qq_data['深证成指']}")
        elif '深证成指' in qq_data:
            print("pytdx未获取到深证成指数据")
        
    except Exception as e:
        print(f"腾讯证券获取数据失败: {e}")

if __name__ == "__main__":
    main()