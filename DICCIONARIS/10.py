alumnes = {
    "Marta": {"edat": 18, "nota_final": 8.5},
    "Joan": {"edat": 19, "nota_final": 6.7}
}

millor = ""
suma = 0

for alumne in alumnes:
    nota = alumnes[alumne]["nota_final"]
    suma = suma + nota

    if millor == "" or nota > alumnes[millor]["nota_final"]:
        millor = alumne

mitjana = round(suma / len(alumnes), 1)

print("Millor nota:", millor)
print("Mitjana:", mitjana)

alumnes["Laia"] = {"edat": 18, "nota_final": 9.1}

millor = ""
suma = 0

for alumne in alumnes:
    nota = alumnes[alumne]["nota_final"]
    suma = suma + nota

    if millor == "" or nota > alumnes[millor]["nota_final"]:
        millor = alumne

mitjana = round(suma / len(alumnes), 1)

print("Millor nota:", millor)
print("Mitjana:", mitjana)