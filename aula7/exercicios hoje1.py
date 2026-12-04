#4)Ler uma lista com 4 notas, em seguida o programa deve exibir as notas e a média.

notas = []
soma = 0

for i in range(4):
  nota = float(input("Digite a nota: "))
  notas.append(nota)
  soma = soma + nota

media = soma / 4

print("Notas:", notas)
print("Média:", media)







#matriz =[ 
 # [1, 2, 3],
# [4, 5, 6],
 # [7, 8, 9]
  
#matriz.append([10,20,30])
#print(matriz[0][1])
#for linha in matriz:
 #  for elemento in linha:
  # print(elemento)

#nova_coluna = [10, 11, 12]
#for i in range(len(matriz)):
 # matriz[i].append(nova_coluna[i])
#print(matriz)