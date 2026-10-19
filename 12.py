text = "Hello World"
text2 = "Hola mon!!!"

iguals = 0

for i in range(len(text)):
    if text[i] == text2[i]:
        print("Coincideix la posició", i, ":", text[i])
        iguals = iguals + 1

print("Nombre de caràcters iguals:", iguals)