casos = int(input())

for i in range(casos):
    valores = input().split()
    valor1 = float(valores[0])
    valor2 = float(valores[1])
    valor3 = float(valores[2])

    media = ((valor1 * 2) + (valor2 * 3) + (valor3 * 5)) / 10

    print(f"{media:.1f}")