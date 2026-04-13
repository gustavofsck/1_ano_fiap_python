import openai
from openai import OpenAI

response = client.responses.create(
    model="gpt-4o-mini",
    input="Hello World",
    temperature=2,
    max_output_tokens=500,

)

print(response.output_text)
