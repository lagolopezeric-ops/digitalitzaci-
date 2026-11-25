textdna = "atggatcattta"

contador = 0

for i in range(len(textdna)):
    if textdna[i] == "a":
        print("He trobat una a a la posició", i)
        contador = contador + 1

print("Total de a:", contador)