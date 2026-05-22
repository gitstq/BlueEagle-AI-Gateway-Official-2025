/**
 * 蓝鹰AI网关 (BlueEagle AI Gateway) - Node.js 调用示例
 * Official Website: https://ahg.codes
 * Base URL: https://ahg.codes/v1
 */

import OpenAI from 'openai';

// ============================================
// 配置 | Configuration
// ============================================
const API_KEY = 'YOUR_API_KEY'; // 替换为你的API Key | Replace with your API key
const BASE_URL = 'https://ahg.codes/v1';

const client = new OpenAI({
  apiKey: API_KEY,
  baseURL: BASE_URL,
});

// ============================================
// 示例1: 基础对话 | Basic Chat Completion
// ============================================
async function basicChat() {
  console.log('='.repeat(50));
  console.log('示例1: 基础对话 | Basic Chat');
  console.log('='.repeat(50));

  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: '介绍一下蓝鹰AI网关的核心优势' },
    ],
    temperature: 0.7,
    max_tokens: 1024,
  });

  console.log(`模型: ${response.model}`);
  console.log(`Token用量: 输入=${response.usage.prompt_tokens}, 输出=${response.usage.completion_tokens}`);
  console.log(`回复:\n${response.choices[0].message.content}\n`);
}

// ============================================
// 示例2: 流式输出 | Streaming Response
// ============================================
async function streamingChat() {
  console.log('='.repeat(50));
  console.log('示例2: 流式输出 | Streaming Chat');
  console.log('='.repeat(50));

  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'user', content: '写一首关于人工智能的短诗' },
    ],
    stream: true,
  });

  process.stdout.write('回复: ');
  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content || '';
    process.stdout.write(content);
  }
  console.log('\n');
}

// ============================================
// 示例3: 调用 Claude | Call Claude Model
// ============================================
async function claudeChat() {
  console.log('='.repeat(50));
  console.log('示例3: Claude 3.5 Sonnet');
  console.log('='.repeat(50));

  const response = await client.chat.completions.create({
    model: 'claude-3-5-sonnet-20241022',
    messages: [
      { role: 'user', content: 'Explain the advantages of BlueEagle AI Gateway in 3 bullet points.' },
    ],
    temperature: 0.7,
  });

  console.log(`回复:\n${response.choices[0].message.content}\n`);
}

// ============================================
// 示例4: 调用 Gemini | Call Gemini Model
// ============================================
async function geminiChat() {
  console.log('='.repeat(50));
  console.log('示例4: Gemini 2.5 Pro');
  console.log('='.repeat(50));

  const response = await client.chat.completions.create({
    model: 'gemini-2.5-pro',
    messages: [
      { role: 'user', content: 'What is quantum computing? Explain in simple terms.' },
    ],
    temperature: 0.7,
  });

  console.log(`回复:\n${response.choices[0].message.content}\n`);
}

// ============================================
// 示例5: 多轮对话 | Multi-turn Conversation
// ============================================
async function multiTurnChat() {
  console.log('='.repeat(50));
  console.log('示例5: 多轮对话 | Multi-turn Chat');
  console.log('='.repeat(50));

  const messages = [
    { role: 'system', content: 'You are a helpful AI assistant.' },
    { role: 'user', content: '我想了解蓝鹰AI网关' },
    { role: 'assistant', content: '蓝鹰AI网关是一个高质量的AI大模型API中转服务，提供统一的OpenAI兼容接口。' },
    { role: 'user', content: '它的价格优势是什么？' },
  ];

  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages,
    temperature: 0.7,
  });

  console.log(`回复:\n${response.choices[0].message.content}\n`);
}

// ============================================
// 主函数 | Main
// ============================================
async function main() {
  console.log('🦅 蓝鹰AI网关 Node.js SDK 调用示例');
  console.log('🦅 BlueEagle AI Gateway Node.js SDK Examples\n');
  console.log(`🌐 官方网站: https://ahg.codes`);
  console.log(`📡 Base URL: ${BASE_URL}\n`);

  // 安装依赖: npm install openai
  // Install dependency: npm install openai

  // 运行示例 (请先替换API_KEY)
  // Run examples (please replace API_KEY first)

  await basicChat();
  // await streamingChat();
  // await claudeChat();
  // await geminiChat();
  // await multiTurnChat();
}

main().catch(console.error);
