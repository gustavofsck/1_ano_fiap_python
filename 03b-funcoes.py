def print_lyrics():
    print("I ain't gona live forever")
    print("I just wanna live while i'm alive")


def boas_vindas(nome):
    print(f'Ola {nome}! Seja bem-vindo')


def soma(num_x , num_y):
    return (num_x + num_y)

nome_digitado = input("Digire seu nome: ")

boas_vindas(nome_digitado)

# nao sabia que dava para fazer isso!
print(soma(10 , 10))

print_lyrics()
