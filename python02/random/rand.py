import random 
numero_sortido = random.randint(1,100)

print("jogo de tentativa e erro")
print("tente adivinhar")

while True : 
    numero = int(input("Adivinhe o número entre 1 e 100: "))
    if numero > numero_sortido:
        print ("O número sorteado é MENOR!")
    elif numero < numero_sortido:
        print ("O número sorteado é MAIOR!")
    else :
        print (f"PARABÉNS!! Você acertou o número!")
        break 
