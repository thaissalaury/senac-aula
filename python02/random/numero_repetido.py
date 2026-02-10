def repetido (number):
    vistos = set ()

    for t in number :
        if t in vistos:
            return t 
        vistos.add(t)
    return None # Caso não exista número repetido

number = [12, 45, 78, 23, 45, 89, 12, 45, 34, 90, 56, 78, 23, 100, 34]
repetição = repetido (number) 

if repetição is not None:
    print("Primeio número repetido: ",repetição)
else: 
    print ("Não há números repetidos na lista")
print("Finalizado!")