# OPERADORES DE ATRIBUICAO

num = 15
print(num)

num += 2
print(num)

# OPERADORES RELACIONAIS

# pular linha
print() 

print(5 > 4)

idade = 20
print(idade == 20)

# guarda como true
maior_idade = idade >= 18
print(maior_idade)

# OPERADORES LOGICOS
# && -> and
# || -> or
# !  -> not

verifica_email = True
verifica_senha = False

login = verifica_email and verifica_senha
print(login)

if login:
    print("Entrar no programa")
    
if not login:
    print("Po cara, acerta ai...")


nota_final = 3

if nota_final < 4:
    print("REPROVADO")
elif nota_final < 6:
    print("RECUPERACAO")
else:
    print("APROVADO")

# pula linha
print()


print("FIM")
