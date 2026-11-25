list_num = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]

for i in range(1, len(list_num)):
    num = list_num[i]
    j = i - 1

    while j >= 0 and list_num[j] > num:
        list_num[j + 1] = list_num[j]
        j = j - 1

    list_num[j + 1] = num

print(list_num)