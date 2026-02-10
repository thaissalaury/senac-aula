numeros = [92, 7, 89, 16, 73, 105, 4, 28, 61, 10]

maior = numeros[0]
menor = numeros[0]

for t in numeros: 
    if t > maior: 
        maior = t
    if t < menor :
        menor = t
print ("Maior número:", maior)
print ("Menor número:", menor)