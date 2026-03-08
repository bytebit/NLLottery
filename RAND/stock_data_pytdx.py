from pytdx.hq import TdxHq_API

def get_stock_data():
    # 创建API实例
    api = TdxHq_API()
    
    # 尝试多个服务器地址
    servers = [
        ('119.147.212.81', 7709),  # 深圳行情主站
        ('119.147.212.80', 7709),  # 深圳行情主站
        ('124.74.236.94', 7709),   # 北京行情主站
        ('124.74.238.157', 7709)   # 北京行情主站
    ]
    
    connected = False
    for server in servers:
        try:
            connected = api.connect(server[0], server[1])
            if connected:
                print(f"成功连接到服务器: {server[0]}:{server[1]}")
                break
        except:
            continue
    
    if not connected:
        raise Exception("连接服务器失败")
    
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

def main():
    try:
        stock_data = get_stock_data()
        print("使用pytdx获取的股票数据:")
        print(f"上证指数: {stock_data['上证指数']}")
        print(f"深证成指: {stock_data['深证成指']}")
    except Exception as e:
        print(f"获取数据失败: {e}")

if __name__ == "__main__":
    main()