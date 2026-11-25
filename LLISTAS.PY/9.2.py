list_num = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]

for i in range(len(list_num)):
    minimo = i

    for j in range(i + 1, len(list_num)):
        if list_num[j] < list_num[minimo]:
            minimo = j

    num = list_num[i]
    list_num[i] = list_num[minimo]
    list_num[minimo] = num

print(list_num)