
#1)Analise a tupla
#numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
#Faça um programa que informe:
#Quantidade de elementos:
#Maior número:
#Menor número:
#Soma:
#Média:
#Quantidade de pares:
#Quantidade de ímpares:
#Quantidade de números maiores que 20:
#Quantidade de números menores que 10:


numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
print(f"A quantidade de elementos é {len(numeros)}")
print(f"O maior número é {max(numeros)}")
print(f"O menor número é {min(numeros)}")
soma = 0
for n in numeros:
    soma = soma + n
print(f"A soma de todos os números é {soma}")
media = soma / len(numeros)
print(f"A média total é {media}")
pares = 0
impares = 0
zeros = 0
for n in numeros:
    if n % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1
print(f"A quantidade de números pares é {pares} e de ímpares, {impares}")
maioresq20 = 0
menoresq10 = 0
for n in numeros:
    if n > 20:
        maioresq20 = maioresq20 + 1
    elif n < 10:
        menoresq10 = menoresq10 + 1
print(f"A quantidade de números maiores que 20 é {maioresq20} e menores que 10, {menoresq10}")
