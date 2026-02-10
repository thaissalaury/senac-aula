palavra1 = input ("Digite uma palavra: ").lower()
palavra2 = input ("Digite uma outra palavra: ").lower()

if sorted (palavra1) == sorted (palavra2):
    print("Existe anagrama")
else: 
    print("Não existe anagrama")