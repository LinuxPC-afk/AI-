import requests
import json

def test_search_steps():
    """测试AI搜索和思考记录功能"""
    # 发送研究请求
    response = requests.post('http://127.0.0.1:5000/research', json={'query': '人工智能发展史'})
    print(f"研究请求状态: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"研究结果前200字符: {data['result'][:200]}...")
        print(f"结果包含中文字符: {any(ord(char) > 127 for char in data['result'])}")
        
        # 检查搜索步骤
        if 'search_steps' in data:
            print(f"搜索步骤数量: {len(data['search_steps'])}")
            for i, step in enumerate(data['search_steps']):
                print(f"步骤 {i+1}: 关键词='{step['keyword']}', 信息='{step['info']}'")
        else:
            print("响应中未找到搜索步骤")
    else:
        print(f"请求失败: {response.text}")

if __name__ == '__main__':
    test_search_steps()