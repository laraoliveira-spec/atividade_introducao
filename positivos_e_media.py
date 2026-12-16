positivos = 0
soma = 0

for i in range(6):
    valor = float(input())

    if valor > 0:
        positivos = positivos + 1
        soma = soma + valor

media = soma / positivos

print(f"{positivos} valores positivos")
print(f"{media:.1f}")