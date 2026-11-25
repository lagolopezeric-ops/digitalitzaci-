list_num = [2, 7, 4, 5, 1, 8, 3, 9, 6, 10]

lista_nueva = []

for i in range(len(list_num) - 1, -1, -1):
    lista_nueva = lista_nueva + [list_num[i]]

print(lista_nueva)