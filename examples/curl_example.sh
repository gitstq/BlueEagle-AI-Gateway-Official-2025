#!/bin/bash
# ============================================
# 蓝鹰AI网关 (BlueEagle AI Gateway) - curl 调用示例
# Official Website: https://ahg.codes
# Base URL: https://ahg.codes/v1
# ============================================

# 配置 | Configuration
API_KEY="YOUR_API_KEY"  # 替换为你的API Key | Replace with your API key
BASE_URL="https://ahg.codes/v1"

echo "🦅 蓝鹰AI网关 curl 调用示例"
echo "🦅 BlueEagle AI Gateway curl Examples"
echo ""

# ============================================
# 示例1: 基础对话 | Basic Chat (GPT-4o)
# ============================================
echo "===== 示例1: GPT-4o 基础对话 ====="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "介绍一下蓝鹰AI网关的核心优势"}
    ],
    "temperature": 0.7
  }' | python3 -m json.tool 2>/dev/null || echo "(请安装python3以格式化JSON输出)"

echo -e "\n"

# ============================================
# 示例2: Claude 3.5 Sonnet
# ============================================
echo "===== 示例2: Claude 3.5 Sonnet ====="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-3-5-sonnet-20241022",
    "messages": [
      {"role": "user", "content": "What is BlueEagle AI Gateway?"}
    ]
  }' | python3 -m json.tool 2>/dev/null || echo "(请安装python3以格式化JSON输出)"

echo -e "\n"

# ============================================
# 示例3: Gemini 2.5 Pro
# ============================================
echo "===== 示例3: Gemini 2.5 Pro ====="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "Explain quantum computing in simple terms."}
    ]
  }' | python3 -m json.tool 2>/dev/null || echo "(请安装python3以格式化JSON输出)"

echo -e "\n"

# ============================================
# 示例4: 流式输出 | Streaming
# ============================================
echo "===== 示例4: 流式输出 (GPT-4o Streaming) ====="
curl "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Say hello in 5 languages"}
    ],
    "stream": true
  }'

echo -e "\n"

# ============================================
# 示例5: 查看模型列表 | List Models
# ============================================
echo "===== 示例5: 查看可用模型列表 ====="
curl -s "${BASE_URL}/models" \
  -H "Authorization: Bearer ${API_KEY}" | python3 -m json.tool 2>/dev/null || echo "(请安装python3以格式化JSON输出)"

echo ""
echo "🌐 更多信息请访问: https://ahg.codes"
