"""
Faça um programa para imprimir:
1
2 2
3 3 3
4 4 4 4
...
n n n n n n n n
Para um n informado pelo usuário. Use uma função que receba um valor n inteiro e imprima até a n-ésima linha.
"""
def imprimir_piramide_numeros(n: int) -> None:
    if n <= 0:
        print("Informe um número inteiro positivo maior que zero.")
        return

    for i in range(1, n + 1):
        print(str(i) + f" {i}" * (i - 1))


n = int(input("Até que número você quer fazer a pirâmide? "))
imprimir_piramide_numeros(n)


