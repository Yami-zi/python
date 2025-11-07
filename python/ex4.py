idade=int(input("Qual a sua idade? "))

if idade < 13:
    print("Criança")
elif idade <= 19:
    print("Adolescente")
else:
    print("Adulto")