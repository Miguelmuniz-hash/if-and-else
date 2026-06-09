nome = input("Qual é o seu nome? ")
cpf = int(input("Digite seu CPF: "))
kgl = int(input("Quantos quilos sua bagagem está pesando?? "))


tipo = {"PREMIUM": 40, "GOLD":30, "REGULAR": 20}

if kgl <= tipo["PREMIUM"]:
    print(f"Parabéns {nome}, Sua bagagem pesa {kgl} kg")

elif kgl <= tipo["GOLD"]:
    print(f"Parabéns {nome}, Sua bagagem pesa {kgl} kg")

elif kgl <= tipo["REGULAR"]:
    print(f"Parabéns {nome}, Sua bagagem pesa {kgl} kg")

elif kgl > 40:
    conta = (kgl - 40) * 2
    print(f"O preço é {conta}")