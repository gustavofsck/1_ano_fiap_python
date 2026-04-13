completion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "Você é um especialista em classificação de sentimentos que sempre classifica um texto usando a logica definida abaixo, em um dos seguintes valores: positivo, negativo ou neutro"
        },

        {
            "role": "user",
            "content": "este restaurante é péssimo"
        },

        {
            "role": "assistant",
            "content": "negativo"
        },
        {
            "role": "user",
            "content": "este restaurante é ótimo"
        },

        {
            "role": "assistant",
            "content": "positivo"
        },
        {
            "role": "user",
            "content": "a comida é mais ou menos boa"
        },

        {
            "role": "assistant",
            "content": "neutro"
        },

        {
            "role": "user",
            "content": "este restaurante é ok"
        }

    ]
)
print(completion.choices[0].message.content)
