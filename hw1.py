n = 5

for i in range(n):
    for j in range(1, n+1):
        print(j, end=' ')
    print()

print()

for i in range(n):
    for j in range(n-4, n+1):
        print(j, end=' ')
    n += 1
    print()