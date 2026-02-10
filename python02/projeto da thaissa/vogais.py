vogal = ("aeiou")
contador = 0
palavra = input("escreva o nome: ")

for letra in palavra:
    if letra in vogal:
        contador +=1
print("quantidade de vogais: " + str(contador)) 