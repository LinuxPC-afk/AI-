import requests
import json

BASE_URL = 'http://127.0.0.1:5000'

def test_research_and_records():
    # 测试进行一次研究
    research_data = {'query': '人工智能的发展历史'}
    response = requests.post(f'{BASE_URL}/research', json=research_data)
    print(f"研究请求状态: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"研究结果: {result['result'][:100]}...")
    
    # 测试获取记录
    response = requests.get(f'{BASE_URL}/records')
    print(f"\n获取记录状态: {response.status_code}")
    
    if response.status_code == 200:
        records = response.json()
        print(f"记录数量: {len(records)}")
        if records:
            print(f"第一条记录: {records[0]['query']} - {records[0]['timestamp']}")
    
    # 测试删除记录（删除第一条记录）
    if records:
        record_id = records[0]['id']
        response = requests.delete(f'{BASE_URL}/records/{record_id}')
        print(f"\n删除记录状态: {response.status_code}")
        
        # 再次获取记录以验证删除
        response = requests.get(f'{BASE_URL}/records')
        if response.status_code == 200:
            records = response.json()
            print(f"删除后记录数量: {len(records)}")

if __name__ == '__main__':
    test_research_and_records()