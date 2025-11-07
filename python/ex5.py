nome=input("Digite seu nome: ")

nomemaiusculo= nome.upper()

nomeminusculo= nome.lower()

nomesemespaço= nome.replace(' ', '')

totaldeletras= len(nomesemespaço)

print("Nome maiusculo ",nomemaiusculo)
print("Nome minusculo ",nomeminusculo)
print("O total de letras foi ",totaldeletras)