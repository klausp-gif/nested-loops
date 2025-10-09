NUMBERS = [67, 45 ,34, 5, 778, 98, 9, 876, 765, 2**5, 7, 65, 467, 87,]
i = 0

while i < len(NUMBERS):
    j = i + 1
    while j < len(NUMBERS): 
        if NUMBERS[j] < NUMBERS[i]:
            # T = NUMBERS[i]
            # NUMBERS[i] = NUMBERS[j]
            # NUMBERS[j] = T
            (NUMBERS[i], NUMBERS[j]) = (NUMBERS[j], NUMBERS[i])
        j += 1
    i += 1
print(NUMBERS)    