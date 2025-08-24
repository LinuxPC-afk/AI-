import requests
import json
import time

def test_persistence():
    # 测试记录持久化功能
    url = 'http://127.0.0.1:5000/research'
    data = {'query': '人工智能发展史'}
    
    # 发送研究请求
    response = requests.post(url, json=data)
    print(f'研究请求状态: {response.status_code}')
    
    if response.status_code == 200:
        result = response.json()
        print(f'研究结果前100字符: {result["result"][:100]}')
        
        # 等待一段时间
        print('等待5秒...')
        time.sleep(5)
        
        # 获取所有记录
        records_response = requests.get('http://127.0.0.1:5000/records')
        if records_response.status_code == 200:
            records = records_response.json()
            print(f'当前记录数量: {len(records)}')
            
            if records:
                latest_record = records[-1]
                print(f'最新记录查询: {latest_record["query"]}')
                print(f'最新记录结果前100字符: {latest_record["result"][:100]}')
                print('记录持久化功能正常工作')
            else:
                print('没有找到任何记录')
        else:
            print(f'获取记录失败: {records_response.status_code}')
    else:
        print(f'研究请求失败: {response.status_code}')
        print(response.text)

if __name__ == '__main__':
    test_persistence()