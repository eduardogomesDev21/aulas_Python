# Um pouco de loops em python

contador = 0

while contador <= 5:
    print(contador)
    contador = contador + 1


for i in range(10):

    if i % 2 == 0:
        continue
    print(i)