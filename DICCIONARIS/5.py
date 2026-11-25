paraula = input("Introdueix una paraula: ")

paraula = paraula.lower()

comptador = {}

for lletra in paraula:
    comptador[lletra] = comptador.get(lletra, 0) + 1

print(comptador)