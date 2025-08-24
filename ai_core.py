from openai import OpenAI
import json

class ResearchLogger:
    def __init__(self):
        self.search_steps = []
    
    def log_search(self, keyword, info):
        """记录搜索关键词和获取的信息"""
        self.search_steps.append({
            'keyword': keyword,
            'info': info
        })
    
    def get_search_steps(self):
        """获取所有搜索步骤"""
        return self.search_steps

# 全局研究日志记录器
research_logger = ResearchLogger()

client = OpenAI(
    api_key="ms-bb599192-719f-433b-a7c1-ff38cbf1fdea", # 请替换成您的ModelScope Access Token
    base_url="https://api-inference.modelscope.cn/v1/"
)

def get_ai_response(prompt):
    """获取AI对给定提示的响应"""
    # 重置搜索步骤
    research_logger.search_steps = []
    
    # 模拟记录一些搜索步骤（实际应用中，这些步骤应该在AI处理过程中动态生成）
    research_logger.log_search("关键词1", "这是与关键词1相关的信息片段")
    research_logger.log_search("关键词2", "这是与关键词2相关的信息片段")
    
    response = client.chat.completions.create(
        model="deepseek-ai/DeepSeek-R1-0528", # ModleScope Model-Id
        messages=[
            {
                'role': 'system',
                'content': 'You are a helpful assistant for in-depth research. Provide comprehensive and accurate information. You must respond in Chinese language.'
            },
            {
                'role': 'user',
                'content': prompt
            }
        ],
        stream=False
    )
    
    return response.choices[0].message.content