import random,os

numero=random.randint(1,100)
mensagens=[]
contador=1

while True:
    os.system('cls')
    if len(mensagens)>0:
        for m in mensagens:
            print(m)
    tentativa=int(input("Adivinhe o número: "))
    if tentativa >numero:
        print(f"Tentativa {contador}, Valor {tentativa} : Muito Alto")
        mensagens.append(f"Tentativa {contador}, Valor {tentativa} : Muito Alto")
        contador+=1
    elif tentativa < numero:
        print(f"Tentativa {contador}, Valor {tentativa} : Muito Baixo")
        mensagens.append(f"Tentativa {contador}, Valor {tentativa} : Muito Baixo")
        contador+=1
    else:
        print("Você encontrou o número!")
        break