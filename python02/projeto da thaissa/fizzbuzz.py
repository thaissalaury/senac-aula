def fizz (x):
    y = x % 3 == 0
    return y

def buzz (x):
    y = x % 5 == 0
    return y 


num = int(input("digite o número: "))

if num % 3 == 0 and num % 5 == 0 : 
    print ("fizzbuzz")
elif  num % 3 == 0 : 
    print ("fizz")
elif num % 5 == 0 : 
    print ("buzz") 
else: 
    print ("o número digitado não se encaixa nos parâmetros")