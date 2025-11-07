frase=input("Digite sua frase: ")
minuscula=frase.lower()
contador=0
vogais="aeiou"

for letra in minuscula:
    if letra in vogais:
        contador+=1
    
print(contador)