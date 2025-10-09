f = ['AY664', 'BA047', 'AF110', 'LH554', 'AY101']
a = ['AY', 'UA', 'LH']
print('flights: ', f)
print('airlines: ', a)

for i in range(len(a)):
    airline = a[i]
    print(f'{airline}: ', end='')
    for j in range(len(f)):
        flight = f[j]
        if flight.startswith(airline):
            print(flight, end=' ')
    print()