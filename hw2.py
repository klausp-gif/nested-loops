a = [67, 67, 67, 2, 3]
b = [2, 3, 4, 5, 6, 8]


for n in range(len(a)):
    for m in range(len(b)):
        if a[n] == b[m]:
            x = True
            break
print(x)                      