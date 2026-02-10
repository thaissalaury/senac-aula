def nao_repetido (number):
    for t in number: 
        if number.count(t) == 1:
            return t
    return None

number02 = [10, 25, 40, 10, 75, 25, 75, 40, 90, 10, 55, 55, 75, 40, 90]
resultado = nao_repetido (number02)

if resultado is not None:
    print("Primeiro número não repetido:", resultado)
else:
    print("Todos os números se repetem")
print("Finalizado!")