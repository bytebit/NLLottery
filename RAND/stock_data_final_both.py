import requests
from pytdx.hq import TdxHq_API

def get_pytdx_stock_data():
    """使用pytdx获取股票数据"""
    from pytdx.util.best_ip import select_best_ip
    
    # 自动选择最优服务器
    print("正在测试最优服务器...")
    try:
        best_ip_info = select_best_ip()
        best_ip = best_ip_info['ip']
        best_port = best_ip_info['port']
        print(f"找到最优服务器: {best_ip}:{best_port}")
    except Exception as e:
        print(f"自动选择最优服务器失败: {e}")
        # 如果自动选择失败，使用默认服务器
        best_ip = '119.147.212.81'
        best_port = 7709
        print(f"使用默认服务器: {best_ip}:{best_port}")
    
    api = TdxHq_API()
    
    # 连接服务器
    try:
        connected = api.connect(best_ip, best_port, time_out=5)
        if not connected:
            raise Exception("pytdx连接服务器失败")
        print(f"pytdx成功连接到服务器: {best_ip}:{best_port}")
    except Exception as e:
        print(f"连接服务器失败: {e}")
        raise
    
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
    response = requests.get(url, headers=headers, timeout=10)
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
    print("开始获取股票数据...")
    
    # 从腾讯证券获取数据（作为基准）
    qq_data = {}
    try:
        print("\n1. 从腾讯证券获取数据:")
        qq_data = get_qq_stock_data()
        print(f"   上证指数: {qq_data.get('上证指数', '未获取到')}")
        print(f"   深证成指: {qq_data.get('深证成指', '未获取到')}")
    except Exception as e:
        print(f"   腾讯证券获取数据失败: {e}")
    
    # 尝试从pytdx获取数据
    pytdx_data = {}
    try:
        print("\n2. 从pytdx获取数据:")
        pytdx_data = get_pytdx_stock_data()
        print(f"   上证指数: {pytdx_data.get('上证指数', '未获取到')}")
        print(f"   深证成指: {pytdx_data.get('深证成指', '未获取到')}")
    except Exception as e:
        print(f"   pytdx获取数据失败: {e}")
    
    # 比较数据是否相同
    print("\n3. 数据比较:")
    if qq_data:
        if '上证指数' in pytdx_data and '上证指数' in qq_data:
            if abs(pytdx_data['上证指数'] - qq_data['上证指数']) < 0.01:
                print("   上证指数数据一致")
            else:
                print(f"   上证指数数据不一致: pytdx={pytdx_data['上证指数']}, 腾讯={qq_data['上证指数']}")
        else:
            print("   无法比较上证指数数据")
        
        if '深证成指' in pytdx_data and '深证成指' in qq_data:
            if abs(pytdx_data['深证成指'] - qq_data['深证成指']) < 0.01:
                print("   深证成指数据一致")
            else:
                print(f"   深证成指数据不一致: pytdx={pytdx_data['深证成指']}, 腾讯={qq_data['深证成指']}")
        else:
            print("   无法比较深证成指数据")
    else:
        print("   无法进行数据比较，腾讯证券数据获取失败")
    
    print("\n获取股票数据完成！")

if __name__ == "__main__":
    main()