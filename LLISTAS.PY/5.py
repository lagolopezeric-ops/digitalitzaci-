list_num = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]

lista_nueva = []

for i in list_num:
    if i not in lista_nueva:
        lista_nueva = lista_nueva + [i]

print(lista_nueva)