import os

mensagem=[]

nome=input("Qual seu nome? ")

while True:
    os.system('cls')
    
    if len(mensagem)>0:
        for m in mensagem:
            print(f"{m['nome']} : {m['texto']}")
    
    texto=input("Digite sua mensagem: ")
    
    if texto.lower() == "sair":
        break
    
    mensagem.append({'nome': nome, 'texto': texto})