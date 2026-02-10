numeros = [ 17 , 22 , 56 , 80 , 91 , 34 , 61 , 19 , 25 , 39 ] 
soma = 0 
for t in numeros: 
    soma += t 
media = soma / len(numeros)
contador = 0
for t in numeros:
    if t >= media :
        contador += 1
        print(t)
print ("quantidade de numeros maiores que a média : " + str(contador)) 