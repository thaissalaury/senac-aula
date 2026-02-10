def soma (x,y): 
    z = x + y 
    return z  
def subtracao (x,y): 
    z = x - y 
    return z  
def multiplicacao (x,y): 
    z = x * y 
    return z 
def divisao (x,y): 
    z = x / y 
    return z   

escolha = input ("digite o número da opção(soma-divisao):") 
if escolha != "" : 

    x = int(input("digite o valor referente a x:"))
    y = int(input("digite o valor referente a y:"))

    if escolha == "soma":
        print(soma(x,y))
    else:
        if escolha == "subtracao":
            print (subtracao(x,y))
        else:
            if escolha == "multiplicacao":
                print (multiplicacao(x,y))
            else:
                if escolha == "divisao":
                    if y != 0 :
                        print (divisao(x,y))
                    else: 
                        print("erro: divisão por zero!") 
else :
    print ("erro: sem operação definida")