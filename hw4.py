n = 6
x = 1

for j in range(n):
    print(f'{x * '*'}{(n-x) * '-'}')
    x += 1

for i in range(n, 0, -1):
    for j in range(i):
        if j % 2 == 0:
            print('*', end='')
        else:
            print('-', end='')
    print()