import ai_core

# 测试 AI 是否会强制输出中文研究报告
def test_chinese_output():
    # 使用英文提示来测试是否强制输出中文
    prompt = "History of artificial intelligence"
    result = ai_core.get_ai_response(prompt)
    print(f"Prompt: {prompt}")
    print(f"Response: {result[:200]}...")
    
    # 检查结果是否包含中文字符
    has_chinese = any('\u4e00' <= char <= '\u9fff' for char in result)
    print(f"Contains Chinese characters: {has_chinese}")

if __name__ == "__main__":
    test_chinese_output()