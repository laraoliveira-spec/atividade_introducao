n = int(input())

saques = 0
bloqueios = 0
ataques = 0

s1_total = 0
b1_total = 0
a1_total = 0

for i in range(n):
    nome = input()

    s, b, a = map(int, input().split())
    s1, b1, a1 = map(int, input().split())

    saques += s
    bloqueios += b
    ataques += a

    s1_total += s1
    b1_total += b1
    a1_total += a1

if saques > 0:
    p_saque = (s1_total / saques) * 100
else:
    p_saque = 0

if bloqueios > 0:
    p_bloqueio = (b1_total / bloqueios) * 100
else:
    p_bloqueio = 0

if ataques > 0:
    p_ataque = (a1_total / ataques) * 100
else:
    p_ataque = 0

print(f"Pontos de Saque: {p_saque:.2f} %.")
print(f"Pontos de Bloqueio: {p_bloqueio:.2f} %.")
print(f"Pontos de Ataque: {p_ataque:.2f} %.")