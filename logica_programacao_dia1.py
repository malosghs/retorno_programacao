
while True:
    try:
        N = int(input("Escreva um numero natural ? :"))
        if N >=0:
            break 
        print("Erro escreva valores > 0")
    except ValueError:
        print("Erro escreva valores naturais ex: 1 , 2 , 3")

if N % 2 == 0 : 
    print("Par")
else: 
    print("impar")

t = 0
for i in range(N + 1):
    t +=i
print(t)

contador = N
while contador > 0:
    print(contador)
    contador -= 1