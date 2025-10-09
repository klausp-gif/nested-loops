def symm_diff(a, b):
    i = 0
    res = []
    while i < len(a):
        if a[i] not in b:
            res.append(a[i])
        i += 1
    j = 0
    while j < len(b):
        if b[j] not in a:
            res.append(b[j])
        j += 1
    return res

a = [4, 4, 6, 11, -2, 3]
b = [5, 11, 11, -3, 3, 5]
print(symm_diff(a, b))