import ai_core

# 测试 ai_core.py 的功能
def test_ai_response():
    prompt = "人工智能的发展历史"
    result = ai_core.get_ai_response(prompt)
    print(f"Prompt: {prompt}")
    print(f"Response: {result}")

if __name__ == "__main__":
    test_ai_response()