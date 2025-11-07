'''Escreva um programa que solicite ao usuário que insira três notas e, em seguida, calcule e exiba a média dessas notas.'''

nota1=float(input("Digite a nota 1: "))
nota2=float(input("Digite a nota 2: "))
nota3=float(input("Digite a nota 3: "))

media=float(((nota1+nota2+nota3)/3))

print("A nota foi ",round(media*2)/2)