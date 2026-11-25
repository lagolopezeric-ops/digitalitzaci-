list_num = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]

list_num2 = []

while len(list_num) > 0:
    minimo = list_num[0]

    for num in list_num:
        if num < minimo:
            minimo = num

    list_num2 = list_num2 + [minimo]

    list_num3 = []
    trobat = False

    for num in list_num:
        if num == minimo and trobat == False:
            trobat = True
        else:
            list_num3 = list_num3 + [num]

    list_num = list_num3

print(list_num2)