from openai import OpenAI
from google.colab import userdata
import os

os.environ["OPENAI_API_KEY"] = userdata.get('OPENAI_API_KEY')

client = OpenAI()


completion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "Você é um especialista em classificação de sentimentos que sempre classifica um texto em um dos seguintes valores: positivo, negativo ou neutro"
        },
        {
            "role": "user",
            "content": "este restaurante é bom"
        }

    ]
)
print(completion.choices[0].message.content)
