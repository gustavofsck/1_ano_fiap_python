import openai
from openai import OpenAI

# OPENAI_API_KEY = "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"

client = OpenAI(api_key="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")

response = client.responses.create(
    model="gpt-4o-mini",
    input="Hello World",
    temperature=2,
    max_output_tokens=500,

)

print(response.output_text)
