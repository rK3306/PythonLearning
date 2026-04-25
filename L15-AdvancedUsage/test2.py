import openai

# 设置你的API密钥
openai.api_key = "sk-C8y2q2FCJ4F5j3bC3d7c8dF4415f4f0e92Ac4386Fa464084"  # 这里填入你自己的OpenAi的API
openai.api_key = "sk-JdICoQVbAREbi7aHF1748bB1C1Eb48D7B6A0351dC51114Ff"
openai.api_base = "https://api.xiaoai.plus/v1"

completion = openai.ChatCompletion.create(
  # model="gpt-3.5-turbo-16k",
  model="gpt-4",
  messages=[
    {"role": "user", "content": "Hello, Nice to meet you"}
  ]
)

print(completion.choices[0].message)

