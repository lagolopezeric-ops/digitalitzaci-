preus = {"motxilla": 45, "llapis": 1, "calculadora": 25}

preus2 = {}

for producte, preu in preus.items():
    if preu > 20:
        preus2[producte] = preu

print(preus2)