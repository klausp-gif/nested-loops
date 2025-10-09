def uniques(numbers):
    i = 0
    while i < len(numbers):
        if numbers[i] in numbers[i+1:]:
            return False
        i += 1
    return True

n = [1, 2, 3, 4, 5]
print(uniques(n))