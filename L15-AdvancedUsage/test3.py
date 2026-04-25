import openai

# 设置你的API密钥
openai.api_key = "sk-C8y2q2FCJ4F5j3bC3d7c8dF4415f4f0e92Ac4386Fa464084"  # 这里填入你自己的OpenAi的API
openai.api_base = "https://api.xiaoai.plus/v1"

# openai.api_key = "sk-JdICoQVbAREbi7aHF1748bB1C1Eb48D7B6A0351dC51114Ff"
openai.api_base = "https://api.xiaoai.plus/v1"


# 要求ChatGPT响应的提示
prompt = "你是ChatGPT原版模型吗"

# 调用ChatGPT API
while prompt not in 'exit':
    prompt = input("input:")
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        # model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=150,
        n=1,
        stop=None
        )

    # 打印ChatGPT的响应
    chatgpt_response = response.choices[0].message['content'].strip()
    print("ChatGPT的回答:\n", chatgpt_response)



# 初始化对话历史
messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

# 进行多次提问
for i in range(5):  # 例如，我们进行3次提问
    # 提示用户输入问题
    prompt = input("请输入你的问题: ")

    # 添加用户问题到对话历史
    messages.append({"role": "user", "content": prompt})

    try:
        # 调用ChatGPT API
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            # model="gpt-4",
            messages=messages,
            temperature=0.7,
            max_tokens=150,
            n=1,
            stop=None
        )

        # 获取ChatGPT的响应
        chatgpt_response = response.choices[0].message['content'].strip()
        print("ChatGPT的回答:\n", chatgpt_response)

        # 将ChatGPT的响应添加到对话历史
        messages.append({"role": "assistant", "content": chatgpt_response})

    except openai.error.InvalidRequestError as e:
        print(f"InvalidRequestError: {e}")
        break
    except Exception as e:
        print(f"An error occurred: {e}")
        break
