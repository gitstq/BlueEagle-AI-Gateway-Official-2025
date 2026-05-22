"""
蓝鹰AI网关 (BlueEagle AI Gateway) - Python 调用示例
Official Website: https://ahg.codes
Base URL: https://ahg.codes/v1
"""

from openai import OpenAI

# ============================================
# 配置 | Configuration
# ============================================
API_KEY = "YOUR_API_KEY"  # 替换为你的API Key | Replace with your API key
BASE_URL = "https://ahg.codes/v1"

# 初始化客户端 | Initialize client
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)


# ============================================
# 示例1: 基础对话 | Basic Chat Completion
# ============================================
def basic_chat():
    """基础对话示例"""
    print("=" * 50)
    print("示例1: 基础对话 | Basic Chat")
    print("=" * 50)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "介绍一下蓝鹰AI网关的核心优势"}
        ],
        temperature=0.7,
        max_tokens=1024
    )

    print(f"模型: {response.model}")
    print(f"Token用量: 输入={response.usage.prompt_tokens}, 输出={response.usage.completion_tokens}")
    print(f"回复:\n{response.choices[0].message.content}\n")


# ============================================
# 示例2: 流式输出 | Streaming Response
# ============================================
def streaming_chat():
    """流式输出示例"""
    print("=" * 50)
    print("示例2: 流式输出 | Streaming Chat")
    print("=" * 50)

    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": "写一首关于人工智能的短诗"}
        ],
        stream=True
    )

    print("回复: ", end="", flush=True)
    for chunk in stream:
        if chunk.choices[0].delta.content is not None:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n")


# ============================================
# 示例3: 调用 Claude | Call Claude Model
# ============================================
def claude_chat():
    """Claude 模型调用示例"""
    print("=" * 50)
    print("示例3: Claude 3.5 Sonnet")
    print("=" * 50)

    response = client.chat.completions.create(
        model="claude-3-5-sonnet-20241022",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Explain the advantages of BlueEagle AI Gateway in 3 bullet points."}
        ],
        temperature=0.7
    )

    print(f"回复:\n{response.choices[0].message.content}\n")


# ============================================
# 示例4: 调用 Gemini | Call Gemini Model
# ============================================
def gemini_chat():
    """Gemini 模型调用示例"""
    print("=" * 50)
    print("示例4: Gemini 2.5 Pro")
    print("=" * 50)

    response = client.chat.completions.create(
        model="gemini-2.5-pro",
        messages=[
            {"role": "user", "content": "What is quantum computing? Explain in simple terms."}
        ],
        temperature=0.7
    )

    print(f"回复:\n{response.choices[0].message.content}\n")


# ============================================
# 示例5: 多轮对话 | Multi-turn Conversation
# ============================================
def multi_turn_chat():
    """多轮对话示例"""
    print("=" * 50)
    print("示例5: 多轮对话 | Multi-turn Chat")
    print("=" * 50)

    messages = [
        {"role": "system", "content": "You are a helpful AI assistant."},
        {"role": "user", "content": "我想了解蓝鹰AI网关"},
        {"role": "assistant", "content": "蓝鹰AI网关是一个高质量的AI大模型API中转服务，提供统一的OpenAI兼容接口。"},
        {"role": "user", "content": "它的价格优势是什么？"}
    ]

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        temperature=0.7
    )

    print(f"回复:\n{response.choices[0].message.content}\n")


# ============================================
# 示例6: Token用量统计 | Token Usage Stats
# ============================================
def token_usage():
    """Token用量统计示例"""
    print("=" * 50)
    print("示例6: Token用量统计 | Token Usage")
    print("=" * 50)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "Hello, how are you?"}
        ]
    )

    usage = response.usage
    print(f"模型: {response.model}")
    print(f"输入Token: {usage.prompt_tokens}")
    print(f"输出Token: {usage.completion_tokens}")
    print(f"总Token: {usage.total_tokens}")
    print(f"\n💡 蓝鹰AI网关按量计费，0.09x超低倍率，额度永不过期！")
    print(f"💡 BlueEagle: Pay-as-you-go, 0.09x rate, credits never expire!\n")


# ============================================
# 主函数 | Main
# ============================================
if __name__ == "__main__":
    print("🦅 蓝鹰AI网关 Python SDK 调用示例")
    print("🦅 BlueEagle AI Gateway Python SDK Examples\n")
    print(f"🌐 官方网站: https://ahg.codes")
    print(f"📡 Base URL: {BASE_URL}\n")

    # 安装依赖: pip install openai
    # Install dependency: pip install openai

    # 运行示例 (请先替换API_KEY)
    # Run examples (please replace API_KEY first)

    basic_chat()
    # streaming_chat()
    # claude_chat()
    # gemini_chat()
    # multi_turn_chat()
    # token_usage()
