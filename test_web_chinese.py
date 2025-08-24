import requests
import json

BASE_URL = 'http://127.0.0.1:5000'

def test_web_chinese_output():
    # 测试进行一次研究（使用英文提示）
    research_data = {'query': 'History of artificial intelligence'}
    response = requests.post(f'{BASE_URL}/research', json=research_data)
    print(f"研究请求状态: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"研究结果前200字符: {result['result'][:200]}...")
        
        # 检查结果是否包含中文字符
        has_chinese = any('\u4e00' <= char <= '\u9fff' for char in result['result'])
        print(f"结果包含中文字符: {has_chinese}")
    
    # 测试获取记录
    response = requests.get(f'{BASE_URL}/records')
    print(f"\n获取记录状态: {response.status_code}")
    
    if response.status_code == 200:
        records = response.json()
        print(f"记录数量: {len(records)}")
        if records:
            print(f"第一条记录: {records[0]['query']} - {records[0]['timestamp']}")

if __name__ == '__main__':
    test_web_chinese_output()