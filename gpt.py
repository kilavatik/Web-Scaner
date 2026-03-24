import openai
openai.api_key = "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"

def gpt(msg):
    res = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "system", "content": msg}]
    )
    return res['choices'][0]['message']['content']