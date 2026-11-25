paraules = ["sol", "lluna", "mar", "cel", "estel"]
grups = {}

for paraula in paraules:
    longitud = len(paraula)
    if longitud not in grups:
        grups[longitud] = []
    grups[longitud] = grups[longitud] + [paraula]

print(grups)