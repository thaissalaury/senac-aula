nomes = ['casa','escola', 'fazenda' ,'sala de aula','cozinha','faxina']

for x in nomes:
    if x !='cozinha' :
       print(x)
    else:
         nomes.remove(x)
         print("nome " + x + " removido")
         print(nomes)
         break 