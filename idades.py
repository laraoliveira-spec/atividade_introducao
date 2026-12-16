soma_idades = 0
idades = 0

idade = int(input())

while idade >= 0:
    soma_idades = soma_idades + idade
    idades = idades + 1
    idade = int(input())

media = soma_idades / idades

print(f"{media:.2f}")