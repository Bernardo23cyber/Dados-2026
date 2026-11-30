#hora = int(input("Digite a hora(0 a 23"))

#SE A HORA ESTIVER ENTRE 8-12
#HORARIO CORMECIAL
#SE A HORA ESTIVER ENTRE 13-14
#HORARIO DE ALMOÇO

a = 1
b = 2
c = not( a<1 or b==2 or a==1)
print(c)
hora = int(input("Digite a hora (0-23): "))
if hora < 0 or hora > 23:
    print("Hora inválida. Digite um valor entre 0 e 23.")
elif hora >= 8 and hora <= 12:
    print("Horario comercial")
elif hora >=13 and hora<=14:
    print("Horario almoco!")
elif hora >= 15 and hora <= 18:
    print("Horario comercial")    
else:
    print("Fora horario comercial")