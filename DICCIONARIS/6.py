frase = input("Introdueix una frase: ")

frase = frase.lower()

paraules = frase.split()

freq = {}

for paraula in paraules:
    paraula = paraula.strip(".,;:!?")
    freq[paraula] = freq.get(paraula, 0) + 1

print(freq)