idade = int(input("digite a sua idade: "))
if idade >= 18 and idade < 60 :
    print ("pode dirigir")
    
else:
    if idade >= 60:
        print ("fazer nova prova") 
        nota = int(input("nota:"))
        if nota >=6 : 
            print ("pode dirigir")
        else: 
            print ("não pode dirigir") 
    else: 
        print ("menor de idade")       