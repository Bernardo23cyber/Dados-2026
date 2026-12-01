idade = 16
possui_habilitaçao = True

if idade >= 18 and possui_habilitaçao:
    print("Pode dirigir")
else:
    print(" Não pode dirigir")

print("Pode dirigir" if idade >= 18 and possui_habilitaçao else" Nao pode dirigir")