numeros = [ 17 , 22 , 56 , 80 , 91 , 34 , 61 , 19 , 25 , 39 ] 
soma = 0 

for t in numeros: 
    soma += t 
    
print('a soma é: '+ str(soma))

media = soma / len(numeros)
print('a media é: ' + str(media)) 
print('números  maiores que a média:')

for t in numeros :
    if t > media :
        print(t)