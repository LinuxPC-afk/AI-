from flask import Flask, render_template, request, jsonify
import sys
import os
import json
from datetime import datetime

# 添加 ai_core.py 所在目录到 Python 路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import ai_core

app = Flask(__name__)

# 记录文件路径
RECORDS_FILE = 'research_records.json'

def load_records():
    """从文件加载研究记录"""
    if os.path.exists(RECORDS_FILE):
        with open(RECORDS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_records(records):
    """将研究记录保存到文件"""
    with open(RECORDS_FILE, 'w', encoding='utf-8') as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

# 初始化研究记录
research_records = load_records()

def get_ai_response(prompt):
    """获取AI对给定提示的响应"""
    return ai_core.get_ai_response(prompt)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/research', methods=['POST'])
def research():
    data = request.json
    query = data.get('query', '')
    if not query:
        return jsonify({'error': '查询不能为空'}), 400
    
    # 调用AI核心功能
    result = get_ai_response(query)
    
    # 获取搜索和思考记录
    search_steps = ai_core.research_logger.get_search_steps()
    
    # 保存研究记录
    record = {
        'id': len(research_records) + 1,
        'query': query,
        'result': result,
        'search_steps': search_steps,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    research_records.append(record)
    
    # 保存记录到文件
    save_records(research_records)
    
    return jsonify({'result': result, 'search_steps': search_steps})

@app.route('/records', methods=['GET'])
def get_records():
    """获取所有研究记录"""
    return jsonify(research_records)

@app.route('/records/<int:record_id>', methods=['GET'])
def get_record(record_id):
    """获取指定ID的研究记录"""
    record = next((record for record in research_records if record['id'] == record_id), None)
    if record:
        return jsonify(record)
    else:
        return jsonify({'error': '记录未找到'}), 404

@app.route('/records/<int:record_id>', methods=['DELETE'])
def delete_record(record_id):
    """删除指定ID的研究记录"""
    global research_records
    research_records = [record for record in research_records if record['id'] != record_id]
    # 保存记录到文件
    save_records(research_records)
    return jsonify({'message': '记录已删除'})

if __name__ == '__main__':
    app.run(debug=True)