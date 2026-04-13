#Usando outros Roles

completion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "responda como um professor"
        },
        {
            "role": "user",
            "content": "Ponto e vírgula são opcionais em JavaScript?"
        }
    ]
)

print(completion.choices[0].message.content)
