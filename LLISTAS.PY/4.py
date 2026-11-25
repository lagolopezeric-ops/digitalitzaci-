list_num = [2, 7, 4, 5, 1, 8, 3, 9, 6, 10]

maxim = list_num[0]
minim = list_num[0]

for i in list_num:
    if i > maxim:
        maxim = i

    if i < minim:
        minim = i

print("El valor màxim és:", maxim)
print("El valor mínim és:", minim)